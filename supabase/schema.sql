-- Run once in the Supabase SQL editor.
-- One row per student. Row level security lets each student read and change only their own row.
create table if not exists public.user_state (
  user_id uuid primary key references auth.users (id) on delete cascade,
  data jsonb not null default '{}'::jsonb check (pg_column_size(data) < 2000000),
  updated_at timestamptz not null default now()
);
grant select, insert, update, delete on public.user_state to authenticated;
alter table public.user_state enable row level security;
create policy "read own state" on public.user_state for select to authenticated using ((select auth.uid()) = user_id);
create policy "create own state" on public.user_state for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "change own state" on public.user_state for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "delete own state" on public.user_state for delete to authenticated using ((select auth.uid()) = user_id);

-- One row per new student. The site writes it once, and only then the owner gets a letter.
create table if not exists public.signups (
  user_id uuid primary key default auth.uid() references auth.users (id) on delete cascade,
  lang text check (char_length(lang) <= 5),
  grade int check (grade between 1 and 13),
  created_at timestamptz not null default now()
);
grant select, insert on public.signups to authenticated;
alter table public.signups enable row level security;
create policy "create own signup" on public.signups for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "read own signup" on public.signups for select to authenticated using ((select auth.uid()) = user_id);

-- Lets a student delete their own account from the settings page.
create or replace function public.delete_me() returns void language sql security definer set search_path = '' as $$
  delete from auth.users where id = auth.uid();
$$;
revoke all on function public.delete_me() from public, anon;
grant execute on function public.delete_me() to authenticated;
