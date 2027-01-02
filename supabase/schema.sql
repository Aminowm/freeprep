-- Run once in the Supabase SQL editor.
-- One row per student. Row level security lets each student read and change only their own row.
create table if not exists public.user_state (
  user_id uuid primary key references auth.users (id) on delete cascade,
  data jsonb not null default '{}'::jsonb check (pg_column_size(data) < 2000000),
  updated_at timestamptz not null default now()
);
alter table public.user_state enable row level security;
revoke all on public.user_state from anon, authenticated;
grant select, insert, update, delete on public.user_state to authenticated;
create policy "read own state" on public.user_state for select to authenticated using ((select auth.uid()) = user_id);
create policy "create own state" on public.user_state for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "change own state" on public.user_state for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "delete own state" on public.user_state for delete to authenticated using ((select auth.uid()) = user_id);

-- One row per new student, written by the function "mail". A second row is impossible, so the owner gets one letter per student.
create table if not exists public.signups (
  user_id uuid primary key references auth.users (id) on delete cascade,
  lang text check (char_length(lang) <= 5),
  grade int check (grade between 1 and 13),
  created_at timestamptz not null default now()
);
alter table public.signups enable row level security;
revoke all on public.signups from anon, authenticated;
grant select, insert on public.signups to service_role;

-- Letters of the last day, so that nobody can send thousands of them from the site. Only hashes are kept.
create table if not exists public.letters (
  id bigint generated always as identity primary key,
  to_hash text not null,
  ip_hash text not null,
  created_at timestamptz not null default now()
);
create index if not exists letters_created_at on public.letters (created_at);
alter table public.letters enable row level security;
revoke all on public.letters from anon, authenticated;

-- Says whether one more letter may go out, and counts it. Gmail stops at 500 letters a day, so the site stops earlier.
-- Without an address it is a note to the owner: these stop first, so that the codes still go out.
create or replace function public.take_letter(p_to text, p_ip text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  perform pg_advisory_xact_lock(420142);
  delete from public.letters where created_at < now() - interval '1 day';
  if (select count(*) from public.letters) >= (case when p_to is null then 300 else 400 end)
    or exists (select 1 from public.letters where to_hash = p_to and created_at > now() - interval '50 seconds')
    or (select count(*) from public.letters where to_hash = p_to and created_at > now() - interval '1 hour') >= 5
    or (select count(*) from public.letters where ip_hash = p_ip and created_at > now() - interval '1 hour') >= 60
  then return false; end if;
  insert into public.letters (to_hash, ip_hash) values (coalesce(p_to, 'owner'), p_ip);
  return true;
end $$;
revoke all on function public.take_letter(text, text) from public, anon, authenticated;
grant execute on function public.take_letter(text, text) to service_role;

-- Lets a student delete their own account from the settings page.
create or replace function public.delete_me() returns void language sql security definer set search_path = '' as $$
  delete from auth.users where id = auth.uid();
$$;
revoke all on function public.delete_me() from public, anon;
grant execute on function public.delete_me() to authenticated;
