"""Which templates feed which topic, and how the mock exams of each course are put together."""
W = str.split
SATM = {
 "1.1": W("lin_both lin_frac lin_paren lin_expr lin_inf lin_none lin_twofrac literal lin_word lin_consec"), "1.2": W("fn_eval fn_find fn_two fn_table fn_mean fn_model fn_comb fn_param"), "1.3": W("slope line_ps perp parallel intercept line_tri line_onk line_std"), "1.4": W("sys_add sys_sub sys_word sys_sum sys_none sys_inf sys_mix"), "1.5": W("ineq ineq_flip ineq_max ineq_min ineq_two ineq_pt ineq_syspt ineq_int"),
 "2.1": W("expand sqbin polysub factor factor2 powers powpow ratexp radsum radrat ratsimp fracadd ident complsq diffsq"), "2.2": W("quadroots quada quadirr vieta disc discpar linquad radeq abseq rateq expeq expeq2"), "2.3": W("quadval zeros vertex quadmin ballmax shift growth halflife exptab compose remainder polyzero"),
 "3.1": W("ratio ratio3 rate kmh density mapscale twostep invprop"), "3.2": W("pct_of pct_what pct_inc pct_change pct_rev pct_two pct_tax pct_ofpct pct_deposit"), "3.3": W("mean median moderange meanmiss freqmean combmean meanrem outlier sdcomp"), "3.4": W("predict residual lbf_line lbf_slope lin_or_exp"), "3.5": W("prob1 twoway dice relfreq orprob indep"), "3.6": W("moe moe_count moe_size generalize causal"),
 "4.1": W("tri_area rect_per trap_area circ_area box_vol cyl_vol sphere pyr_vol scale_area shaded fill_cyl"), "4.2": W("ang_tri ang_iso ang_ext ang_par ang_alg poly_ang similar shadow tri_ineq midline"), "4.3": W("pyth pyth_irr sohcah cofunc elev t3060 pythid"), "4.4": W("circ_eq circ_gen arc inscr tangent chord rad_deg")}
CSCA = {
 "1.1": W("set_ops set_comp set_sub set_int set_count"), "1.2": W("ineq quadineq absineq ratineq ineq_two expineq"), "2.1": W("domain parity oddval inverse monot piecewise vertex compose shift"), "2.2": W("logval logsum logeq logeq2 logbase logineq expeq expeq2 expineq"), "2.3": W("trigval trigeq trigsimp trigrange doubleang pythid periodic rad_deg cofunc"), "2.4": W("arith_n arith_d arith_sum arith_prop geo_n geo_sum geo_inf geo_mean recur sn_to_an"), "2.5": W("der_poly der_rule tan_slope extrema maxseg motion_der"),
 "3.1": W("slope perp parallel line_ps circ_eq circ_gen tangent line_circle dist midpoint"), "3.2": W("ellipse hyper parab line_circle"), "3.3": W("vec_lin vec_dot vec_perp vec_len vec_angle"), "3.4": W("cx_mul cx_div cx_mod cx_pow cx_quad cx_eq cx_real"), "3.5": W("cube_diag cone_slant cyl_surf pyr_apoth prism inscr_solid pyr_vol sphere cyl_vol box_vol"),
 "4.1": W("prob1 dice noreplace orprob indep combprob comb perm combtwo digits"), "4.2": W("mean variance median freqmean sdcomp lintrans combmean"), "4.3": W("normal normsym zscore normcmp binom")}
ENTM = {
 "1.1": W("powers powpow ratexp radsum radrat"), "1.2": W("expand sqbin factor factor2 ratsimp fracadd complsq diffsq polysub ident trigsimp"), "1.3": W("logval logsum logbase z_match_val"), "2.1": W("quadroots vieta disc discpar rateq quadineq ratineq absineq abseq radeq z_roots_multi z_ineq_multi"), "2.2": W("expeq expeq2 logeq logeq2 logineq expineq z_match_eq"), "2.3": W("sys_add sys_sub sys_sum linquad sys_word sys_mix sys_none"), "2.4": W("trigval trigeq trigsimp trigrange doubleang pythid"),
 "3.1": W("domain parity oddval inverse monot piecewise periodic vertex compose"), "3.2": W("der_poly der_rule tan_slope extrema maxseg motion_der z_match_der"), "3.3": W("antider antipoint defint area_par inttrig"), "3.4": W("arith_n arith_d arith_sum arith_prop geo_n geo_sum geo_inf geo_mean recur sn_to_an z_prog_multi"),
 "4.1": W("tri_area pyth ang_tri ang_iso ang_ext lawcos lawsin heron incirc similar sohcah midline"), "4.2": W("rhombus trap_area par_area rect_per circ_area arc inscr tangent chord poly_ang z_match_fig"), "4.3": W("vec_lin vec_dot vec_perp vec_len vec_angle dist midpoint circ_eq line_circle"), "4.4": W("cube_diag cone_slant cyl_surf pyr_apoth prism inscr_solid pyr_vol sphere cyl_vol box_vol"),
 "5.1": W("comb perm arrange digits combtwo"), "5.2": W("prob1 dice noreplace orprob indep combprob mean median moderange variance binom")}
ENTL = {
 "1.1": W("pct_of pct_what pct_inc pct_change pct_rev pct_two pct_deposit pct_ofpct ratio ratio3 mapscale"), "1.2": W("w_work w_meet w_age w_mix w_water w_price w_heads w_boat w_frac invprop rate"), "1.3": W("u_time u_conv u_speed u_cmp u_temp mapscale"), "2.1": W("t_read t_pct t_bar t_pie t_tariff"), "2.2": W("mean median moderange meanmiss freqmean combmean meanrem outlier"), "2.3": W("prob1 dice relfreq orprob indep twoway noreplace"), "3.1": W("p_next p_day p_last p_match p_who p_sets p_code"), "3.2": W("tri_area rect_per trap_area circ_area g_tiles g_paint g_fence g_cut g_cubes g_wheel")}
CALC = {
 "1.1": W("c_lim_graph c_lim_table c_lim_hole c_lim_laws"), "1.2": W("c_lim_fac c_lim_fac2 c_lim_conj c_lim_frac c_lim_abs c_lim_laws"), "1.3": W("c_lim_trig c_lim_cos c_squeeze c_lim_trig2"), "1.4": W("c_cont_k c_cont_hole c_disc_type c_ivt c_ivt_root c_cont_ab"), "1.5": W("c_lim_inf c_lim_inf_root c_vasym c_hasym c_onesided_inf c_growth"),
 "2.1": W("c_def1 c_def2 c_def3 c_avg_rate c_table_est c_diffable c_corner"), "2.2": W("c_pow1 c_pow2 c_tanline c_htan"), "2.3": W("c_prod c_quot c_prod_tab c_quot2"), "2.4": W("c_trans1 c_trans2 c_trans3 c_expb"),
 "3.1": W("c_chain1 c_chain2 c_chain_tab c_chain3"), "3.2": W("c_impl1 c_impl2 c_impl3"), "3.3": W("c_inv1 c_inv_tab c_invtrig c_inv_el"), "3.4": W("c_high1 c_high2 c_high3"),
 "4.1": W("c_mot1 c_mot2 c_mot3 c_mot_graph c_rate_mean"), "4.2": W("c_rel1 c_rel_ladder c_rel_cone c_rel_shadow"), "4.3": W("c_lin1 c_lin2 c_lin3"), "4.4": W("c_lhop1 c_lhop2 c_lhop3 c_lhop_when"),
 "5.1": W("c_mvt c_mvt2 c_mvt_bound c_evt"), "5.2": W("c_incdec c_fder c_fder_graph c_crit"), "5.3": W("c_conc c_infl2 c_second c_infl_fpp"), "5.4": W("c_opt1 c_opt_box c_opt_par c_opt_profit"),
 "6.1": W("c_riem c_riem_over c_riem_lim c_int_geo"), "6.2": W("c_ftc1 c_ftc2 c_intprop c_accum"), "6.3": W("c_anti1 c_anti2 c_defi c_defi2"), "6.4": W("c_sub1 c_sub2 c_sub3 c_sub_trig"),
 "7.1": W("c_slope_match c_slope_pt c_slope_horiz c_slope_sol"), "7.2": W("c_sep1 c_sep2 c_sep3"), "7.3": W("c_exp1 c_half c_exp_model"),
 "8.1": W("c_avgval c_avgval2 c_avg_inv"), "8.2": W("c_motint1 c_dist c_dist_graph c_flow"), "8.3": W("c_area1 c_area_set c_area_y"), "8.4": W("c_vol1 c_washer c_cross")}
FRQ = W("c_frq_rate c_frq_table c_frq_area c_frq_de c_frq_motion c_frq_graph")

# languages: 0 English, 1 Russian, 2 Kazakh. `old` is the hand-written bank that is kept next to the generated one.
# A part of a mock: title, minutes, how many questions, {topic: weight}, extras.
def w(plan, **k): return {t: k.get("u" + t.split(".")[0], 1) for t in plan}
COURSES = {
 "sat-math": dict(langs=[0], plan=SATM, num=.25, old="sat_math", parts=[("Math, Module 1", 35, 22, w(SATM, u1=1.25, u2=2.1, u3=.45, u4=.7)), ("Math, Module 2", 35, 22, w(SATM, u1=1.25, u2=2.1, u3=.45, u4=.7))], up=True),
 "csca-math": dict(langs=[0], plan=CSCA, old="csca_math", parts=[("Mathematics (no calculator)", 60, 48, w(CSCA))]),
 "ent-math": dict(langs=[1, 2], plan=ENTM, old="ent_math", parts=[("Математика", 100, 40, w(ENTM))], ent=True),
 "ent-mathlit": dict(langs=[1, 2], plan=ENTL, old="ent_mathlit", parts=[("Математическая грамотность", 20, 10, w(ENTL))]),
 "ap-calculus-ab": dict(langs=[0], plan=CALC, old="ap_calc", parts=[("Section I, Part A (no calculator)", 60, 30, w(CALC)), ("Section I, Part B (calculator allowed)", 45, 15, w(CALC)), ("Section II, free response", 90, 6, None)], frq=FRQ),
}
# Share of easy, medium and hard questions in an easy, medium and hard mock.
MIX = {1: (.6, .3, .1), 2: (.3, .45, .25), 3: (.1, .35, .55)}
LEVELS = [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]
COURSES["ent-math"]["ctx"] = {"x_hall": "3.4", "x_ball": "3.1", "x_shop": "1.2", "x_yurt": "4.4", "x_box": "5.2", "x_taxi": "3.1"}
# Courses that still have only the hand-written bank.
for cid, old in {"sat-rw": "sat_rw", "ielts": "ielts", "topik-1": "topik1"}.items(): COURSES[cid] = dict(langs=[0], old=old)
MODULES = W("algebra quad dataq geometry functions calc mathlit")
TITLES_KK = {"Математика": "Математика", "Математическая грамотность": "Математикалық сауаттылық"}
