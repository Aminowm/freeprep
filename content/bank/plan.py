"""Which templates feed which topic, and how the mock exams of each course are put together."""
from . import reading, facts, topik, ielts, ielts_talk, act_eng, act_sciq, act_math, csp_fr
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
CALB = {
 "1.1": W("c_lim_graph c_lim_table c_lim_hole c_lim_laws c_lim_fac c_lim_fac2 c_lim_conj c_lim_frac c_lim_abs c_lim_trig c_lim_cos c_squeeze c_lim_trig2"), "1.2": CALC["1.4"], "1.3": CALC["1.5"],
 "2.1": CALC["2.1"], "2.2": CALC["2.2"] + CALC["2.3"] + CALC["4.3"], "2.3": CALC["2.4"], "3.1": CALC["3.1"] + CALC["3.4"], "3.2": CALC["3.2"], "3.3": CALC["3.3"],
 "4.1": CALC["4.1"] + CALC["8.2"], "4.2": CALC["4.2"], "4.3": CALC["4.4"], "5.1": CALC["5.1"], "5.2": CALC["5.2"] + CALC["5.3"], "5.3": CALC["5.4"],
 "6.1": CALC["6.1"], "6.2": CALC["6.2"] + CALC["6.3"] + CALC["6.4"], "6.3": W("b_parts_u b_parts1 b_parts2 b_parts_tab b_parts_twice b_parts_ln"), "6.4": W("b_pf_dec b_pf_int b_pf_expand b_pf_def b_pf_long"), "6.5": W("b_imp_p b_imp_exp b_imp_xexp b_imp_atan b_imp_disc b_imp_which b_imp_pf"),
 "7.1": CALC["7.1"], "7.2": W("b_eul1 b_eul2 b_eul_tab b_eul_over b_eul_back"), "7.3": CALC["7.2"] + CALC["7.3"], "7.4": W("b_log_cap b_log_fast b_log_rate b_log_sol b_log_read b_log_conc"),
 "8.1": CALC["8.3"] + CALC["8.1"], "8.2": CALC["8.4"], "8.3": W("b_arc_set b_arc_val b_arc_nice b_arc_which b_arc_par"),
 "9.1": W("b_par_slope b_par_trig b_par_second b_par_line b_par_vert b_par_elim"), "9.2": W("b_vec_vel b_vec_speed b_vec_pos b_vec_dist b_vec_time"), "9.3": W("b_pol_conv b_pol_set b_pol_full b_pol_petal b_pol_btw b_pol_slope"),
 "10.1": W("s_geo s_geo_x s_nth s_p s_which s_ratio s_alt s_comp s_tel s_part s_pval"), "10.2": W("t_coef t_tab t_back t_appr t_poly t_comp t_ode"), "10.3": W("e_alt e_altn e_lag e_lagm e_fn e_sign e_int"), "10.4": W("w_rad w_int w_known w_sub w_term w_geo w_must w_sum")}
PREC = {
 "1.1": W("pc_arc_fn pc_arc_tab pc_conc_tab pc_deg_tab pc_rate_word pc_rate_mean pc_arc_join"), "1.2": W("pc_mult pc_conj pc_pineq pc_fromz pc_binom pc_even polyzero remainder"),
 "1.3": W("pc_end pc_end_fac pc_end_which pc_end_rat pc_slant pc_end_exp"), "1.4": W("pc_hole pc_va pc_rzero pc_rlim pc_rbuild ratsimp rateq ratineq"),
 "2.1": W("arith_n geo_n pc_seq_lin pc_seq_geo pc_seq_type recur arith_d geo_mean"), "2.2": W("growth halflife exptab pc_exp_two pc_exp_unit pc_exp_same pc_exp_pct"), "2.3": W("logval logsum logeq logeq2 logbase logineq pc_log_expand pc_log_dom pc_exp_log pc_log_cond"),
 "2.4": W("inverse compose pc_inv_tab pc_inv_exp pc_inv_pt pc_inv_dom pc_comp_find"), "2.5": W("pc_semi_model pc_semi_which pc_semi_slope pc_semi_scale pc_semi_two lin_or_exp residual"),
 "3.1": W("pc_unit_pt pc_quadr pc_same pc_sin_beh rad_deg trigval pythid"), "3.2": W("pc_sin_amp pc_sin_eq pc_sin_ctx pc_sin_phase pc_sin_graph"), "3.3": W("pc_tan_val pc_tan_per pc_tan_asym pc_sec_rng pc_ident"),
 "3.4": W("pc_arcs pc_trig_list pc_trig_count pc_trig_quad pc_trig_ineq pc_sum doubleang"), "3.5": W("pc_pol_rect pc_pol_same pc_pol_rose pc_pol_eq pc_pol_dist pc_pol_avg"),
 "4.1": W("pc_par_pt pc_par_ext pc_par_dir pc_par_seg pc_par_circ"), "4.2": W("pc_vec_unit pc_vec_pts pc_vec_comp pc_vec_orth vec_lin vec_dot vec_len vec_angle"), "4.3": W("pc_mat_det pc_mat_mul pc_mat_vec pc_mat_inv pc_mat_sing pc_mat_dim pc_mat_area"),
 "4.4": W("pc_lt_find pc_lt_map pc_lt_area pc_lt_rot pc_lt_comp pc_lt_back pc_markov")}
STAT = {
 "1.1": W("st_skew st_iqr st_out st_trans st_resist st_box st_var meanmiss sdcomp freqmean"), "1.2": W("st_emp st_norm_p st_norm_inv st_norm_sig st_z_mean zscore normcmp"),
 "1.3": W("st_samp st_bias st_param st_strat st_digits"), "1.4": W("st_exp_id st_exp_n st_exp_type st_exp_block st_conf st_scope st_blind"),
 "2.1": W("st_cond st_add st_ind st_bayes st_atleast noreplace"), "2.2": W("st_ev st_rvsd st_rvmiss st_rvlin st_rvsum st_game st_rvnorm"), "2.3": W("st_bin_sd st_bin_ex st_bin_cum st_bin_which st_bin_unus"), "2.4": W("st_sdp st_sdm st_clt st_sdprob st_unb st_cond10"),
 "3.1": W("st_ci st_ci_int st_ci_lev st_ci_wid st_ci_n st_ci_mid st_ci_claim"), "3.2": W("st_h0 st_z st_pv st_pv_int st_dec st_err st_pow"), "3.3": W("st_2p_pool st_2p_z st_2p_ci st_2p_int st_2p_h st_2p_cond"), "3.4": W("st_x_exp st_x_df st_x_gof st_x_which st_x_h st_x_dec st_x_big"),
 "4.1": W("st_t_df st_t_ci st_t_why st_t_int st_t_mid st_t_cond"), "4.2": W("st_tt_h st_tt st_tt_pv st_tt_dec st_tt_ci st_tt_sig"), "4.3": W("st_2m_se st_2m_t st_2m_h st_2m_int st_2m_ci st_2m_proc"), "4.4": W("st_pa_which st_pa_mean st_pa_t st_pa_h st_pa_why"),
 "5.1": W("st_r_plot st_r_prop st_r_strong st_r_out st_r_curve"), "5.2": W("st_ls_slope st_ls_int st_ls_b st_r2 st_ls_def"), "5.3": W("st_res st_res_sign st_res_plot st_res_s st_res_inf st_res_sum"), "5.4": W("st_sl_t st_sl_df st_sl_ci st_sl_h st_sl_int st_sl_cond")}
FRQS = [{"st_f_des": "1.4", "st_f_samp": "1.3"}, {"st_f_reg": "5.2", "st_f_desc": "1.1"}, {"st_f_prop": "3.2", "st_f_mean": "4.2"}, {"st_f_multi": "2.3", "st_f_multi2": "2.4"}]
FRQP = [{"pc_f_fun": "2.4"}, {"pc_f_exp": "2.2", "pc_f_quad": "1.1"}, {"pc_f_per": "3.2"}, {"pc_f_sym": "3.4"}]
FRQB = [{"b_frq_vec": "9.2", "b_frq_polar": "9.3"}, {"c_frq_rate": "6.2", "c_frq_table": "6.1"}, {"c_frq_area": "8.2", "c_frq_graph": "5.2"}, {"b_frq_log": "7.4", "c_frq_de": "7.3"}, {"c_frq_motion": "4.1"}, {"b_frq_ser": "10.4"}]
FRQ = W("c_frq_rate c_frq_table c_frq_area c_frq_de c_frq_motion c_frq_graph")

# Physics: the same templates serve three exams.
KIN = W("p_avg_v p_disp_dist p_acc p_s_uat p_v2 p_fall p_up p_nth p_two_legs"); GRA = W("p_vt_area p_vt_slope p_xt_slope p_xt_parts p_vt_back p_at_dv"); PRO = W("p_proj_h p_proj_speed p_proj_ang p_proj_top"); VEC = W("p_vec_sum p_vec_comp p_vec_range p_vec_boat p_scalar")
NEW = W("p_f_ma p_net2 p_f_kin p_third p_lift p_two_blocks p_atwood"); FRI = W("p_fric p_fric_a p_fric_stop p_fric_static p_fric_inc"); SPR = W("p_spring p_spring_hang p_spring_graph p_spring_two p_spring_a"); CIR = W("p_ac p_fc p_circ_ratio p_period p_turn_mu p_bridge"); GRV = W("p_grav_ratio p_grav_g p_weight p_grav_h")
ENE = W("e_work e_work_sign e_work_graph e_ke e_pe e_spring e_wke e_cons e_cons_spring e_loss e_loop e_change e_power e_eff"); MOM = W("k_mom k_imp k_bounce k_imp_graph k_recoil k_stick k_headon k_elastic k_swap k_2d")
OSC = W("o_freq o_eq o_graph o_spring o_where o_pend o_energy"); WAV = W("v_wave v_crest v_string v_concept")
ELS = W("q_coulomb q_coul_ratio q_contact q_count q_field q_point q_volt q_cap q_cap_ratio q_dust q_mid q_signs"); DCC = W("i_ohm i_charge i_wire i_conn i_mixed i_split i_emf i_power i_heat i_graph"); MAG = W("b_amp b_lor b_radius b_float b_dir b_zero"); IND = W("u_flux u_far u_rod u_self u_trans u_graph u_lenz")
MKT = W("t_mol t_kin t_kelvin"); GAS = W("t_boyle t_isobar t_clap t_mend t_proc"); THE = W("t_first t_isobar_work t_pv_graph t_engine t_heat t_mix t_melt")
OPT = W("g_mirror g_snell g_depth g_lens g_dpt g_image"); WOP = W("w_grating w_order w_young w_path w_lam w_name w_scale"); PHO = W("h_photon h_ein h_red h_stop h_graph h_what h_ratio h_power"); NUC = W("n_decay n_react n_half n_graph n_mass n_rays")
PHY1 = {
 "1.1": VEC, "1.2": KIN, "1.3": GRA, "1.4": PRO,
 "2.1": NEW, "2.2": W("p_fbd p_normal p_ropes p_incline p_lift"), "2.3": FRI, "2.4": SPR, "2.5": CIR, "2.6": GRV,
 "3.1": W("e_work e_work_sign e_work_graph"), "3.2": W("e_ke e_pe e_spring e_wke"), "3.3": W("e_cons e_cons_spring e_loss e_loop e_change"), "3.4": W("e_power e_eff"),
 "4.1": W("k_mom k_imp k_bounce k_imp_graph"), "4.2": W("k_recoil k_stick k_headon k_swap"), "4.3": W("k_stick k_headon k_elastic k_swap k_2d"),
 "5.1": W("r_wat r_theta r_w2 r_link r_rev r_wgraph"), "5.2": W("r_torque r_tnet r_alpha r_pull r_drop r_tidea"), "5.3": W("r_points r_shape r_axis r_iratio r_ifind r_iidea"), "5.4": W("s_lever s_beam r_seesaw r_rodpiv r_cable r_support r_eqidea"),
 "6.1": W("r_rke r_rkeratio r_rwork r_rodfall r_massdrop r_keidea"), "6.2": W("r_L r_Limp r_skater r_ldrop r_lchild r_lidea"), "6.3": W("r_rollv r_rollsplit r_rollh r_rolla r_race r_rollidea"), "6.4": W("r_orbv r_kepler r_ellipse r_orbE r_orbidea r_orbnum p_grav_h"),
 "7.1": W("o_freq o_eq o_graph o_spring o_where"), "7.2": W("o_pend r_pratio r_pcount r_pspeed r_pgraph r_t2 r_pidea"), "7.3": W("o_energy o_where e_cons_spring"),
 "8.1": W("f_rho f_press f_hydro f_pascal"), "8.2": W("f_arch f_float f_arch_rope"), "8.3": W("f_cont r_flow r_branch r_contratio r_contdiam r_contidea"), "8.4": W("r_bernh r_torr r_bernup r_torrange r_wing r_bernidea")}
PHYC = {
 "1.1": KIN + GRA + PRO + VEC, "1.2": NEW + FRI + SPR + W("p_fbd p_normal p_ropes p_incline"), "1.3": ENE, "1.4": MOM, "1.5": CIR + GRV, "1.6": OSC + WAV,
 "2.1": ELS, "2.2": DCC, "2.3": MAG, "2.4": IND, "3.1": MKT, "3.2": GAS, "3.3": THE, "4.1": OPT, "4.2": WOP, "5.1": PHO, "5.2": W("n_comp n_bohr n_level n_ion n_charge n_idea"), "5.3": NUC}
PHYE = {
 "1.1": KIN + GRA + PRO + CIR[:4] + W("z_move_multi z_match_xt"), "1.2": NEW + FRI + SPR + GRV + W("p_normal p_incline p_turn_mu p_bridge z_dyn_multi z_match_mech"), "1.3": ENE + MOM + W("z_cons_multi z_match_energy"), "1.4": W("s_lever s_beam s_pulley f_rho f_press f_hydro f_pascal f_arch f_float f_arch_rope z_hydro_multi"),
 "2.1": MKT, "2.2": GAS + W("z_gas_multi z_match_gas"), "2.3": THE + W("z_match_heat"),
 "3.1": ELS + W("z_charge_multi"), "3.2": DCC + W("z_circ_multi z_match_res"), "3.3": MAG, "3.4": IND + W("z_match_el"),
 "4.1": OSC + W("z_match_osc"), "4.2": WAV + W("z_wave_multi"), "4.3": OPT + W("z_lens_multi"), "4.4": WOP + W("z_match_light"),
 "5.1": PHO + W("z_photo_multi"), "5.2": W("n_comp n_bohr n_charge n_idea") + NUC + W("z_nuc_multi z_match_nuc z_match_rays"), "5.3": W("a_planet a_kepler a_parallax a_light a_hubble a_wien a_height a_star a_mag a_syn z_match_sky")}
# Chemistry: a letter for the subject, then the names of its templates.
def Q(c, names): return [f"q{c}_{x}" for x in names.split()]
CHA, CHP, CHB = Q("a", "parts ion conf outer unpair iso_e mean isotope find deck true"), Q("p", "find place trend order ionrad oxide percent deck"), Q("b", "type which row lattice polar formula name sigma shape hyb deck true")
CHC, CHW, CHY = Q("c", "M nm V N atoms dens which mixgas deck"), Q("w", "el mass most emp hyd dens ore"), Q("y", "coef mass yield imp lim gasvol")
CHS, CHR = Q("s", "w dil mix c dilc neut ph solub rho strong ions hyd ppt ionic deck"), Q("r", "rate vh law lech press K Kval eqm heat bond deck true")
CHX, CHE = Q("x", "on which half agent is coef role deck"), Q("e", "prod which melt far amt cell deck")
CHM, CHN, CHT, CHL = Q("m", "act disp acid h2 plate iron triv chain get deck"), Q("n", "chain anh oxt halo test gas deck"), Q("t", "type find class react prod"), Q("l", "sep prep collect glass deck true")
CHH, CHO, CHZ, CHV = Q("h", "name draw class iso carb mark burn M react br deck"), Q("o", "class group name deg calc test chain deck"), Q("z", "triv ester calc react find deck"), Q("v", "name base pep calc react deck true")
CHEC = {
 "1.1": CHC + CHW, "1.2": CHT + Q("y", "coef mass lim yield") + ["qs_ionic", "qx_is"], "1.3": CHS,
 "2.1": CHA, "2.2": CHP, "2.3": CHB, "2.4": CHR, "2.5": CHX + CHE, "3.1": CHM, "3.2": CHN,
 "4.1": CHH, "4.2": CHO + CHZ + Q("v", "name base react deck"), "4.3": CHL + ["qn_test", "qn_gas"]}
CHAP = {
 "1.1": W("ac_comb ac_mixt ac_mfor ac_hydr ac_most ac_mdeck") + Q("c", "M nm N atoms which") + Q("w", "el mass most emp hyd"),
 "1.2": W("ac_msavg ac_msid ac_msab ac_mspair ac_msdeck") + Q("a", "mean isotope parts"),
 "1.3": W("ac_cfion ac_pesid ac_pesn ac_coul ac_cfkind ac_cfdeck") + Q("a", "conf outer unpair iso_e ion"),
 "1.4": W("ac_ieid ac_ierank ac_ionsize ac_zeff ac_trdeck") + Q("p", "order ionrad place"),
 "2.1": W("ac_pe ac_latt ac_lratio ac_alloy ac_solid ac_blen ac_bodeck") + Q("b", "type which polar formula"),
 "2.2": W("ac_lwval ac_lwlp ac_lwfc ac_lwoct ac_lwdeck") + Q("b", "sigma"),
 "2.3": W("ac_rsord ac_rsavg ac_rslen ac_rswhich ac_rsdeck"),
 "2.4": W("ac_vsg ac_vsa ac_vsp ac_vsc ac_vsdeck") + Q("b", "shape hyb"),
 "3.1": W("ad_ftype ad_fbp ad_fvap ad_fpair ad_fsol ad_fdeck"),
 "3.2": W("ad_gas ad_gasm ad_gaspart ad_gascomb ad_gasrx ad_gaswat ad_gaske ad_gasmax ad_gdeck"),
 "3.3": W("ad_soion ad_somix ad_soprep ad_sorf ad_sodil ad_sdeck") + Q("s", "c dilc"),
 "3.4": W("ad_spe ad_spbeer ad_spline ad_sptype ad_sprank ad_spdeck"),
 "4.1": W("ad_nieq ad_nisp ad_niab ad_nideck") + Q("s", "ionic ppt strong ions"),
 "4.2": W("ad_stleft ad_stgrav ad_stsol ad_stgas ad_stdeck") + Q("y", "coef mass yield lim gasvol"),
 "4.3": W("ad_tieq ad_tirx ad_tisol ad_tierr ad_tivol ad_tideck") + Q("s", "neut"),
 "4.4": W("ad_rxhalf ad_rxboth ad_rxmol ad_rxdeck") + Q("x", "on which half agent is coef"),
 "5.1": W("ae_rel ae_init ae_fact ae_unit ae_half ae_integ ae_plot ae_rdeck") + Q("r", "rate law"),
 "5.2": W("ae_mrate ae_minter ae_mover ae_melem ae_mdiag ae_mdeck"),
 "5.3": W("ae_diag ae_dcalc ae_arr ae_slope ae_edeck"),
 "5.4": W("ae_cdiag ae_ceff ae_cfac ae_ckind ae_cdeck"),
 "6.1": W("ae_q ae_qmetal ae_qsol ae_qph ae_hcurve ae_qdeck"),
 "6.2": W("ae_hform ae_hst ae_hsign ae_hdeck") + Q("r", "heat"),
 "6.3": W("ae_hess ae_hess3 ae_hscale ae_hsum ae_hsdeck"),
 "6.4": W("ae_bond ae_bcount ae_bsgn ae_bdeck") + Q("r", "bond"),
 "7.1": W("ag_kexp ag_kmod ag_kcomb ag_ice ag_icesq ag_qk ag_kpp ag_kdeck") + Q("r", "K Kval eqm"),
 "7.2": W("ag_levol ag_leadd ag_letemp ag_leyield ag_legraph ag_ledeck") + Q("r", "lech press"),
 "7.3": W("ag_spexp ag_spks ag_spq ag_spcom ag_sprank ag_spdeck"),
 "8.1": W("ag_phc ag_phmix ag_phdil ag_phkw ag_phdeck") + Q("s", "ph"),
 "8.2": W("ag_wph ag_wka ag_wkb ag_wrank ag_wconj ag_wstr ag_wdeck") + Q("s", "hyd"),
 "8.3": W("ag_hh ag_hhr ag_hhmix ag_hhadd ag_hhmake ag_hhpick ag_hhcap ag_hhdeck"),
 "8.4": W("ag_tcurve ag_tind ag_tspec ag_tpart ag_teq ag_tdeck"),
 "9.1": W("ah_scalc ah_ssign ah_srank ah_sph ah_sdeck"),
 "9.2": W("ah_gcalc ah_gt ah_gsign ah_gk ah_gform ah_gcoup ah_gq ah_gdeck"),
 "9.3": W("ah_ecell ah_espon ah_eparts ah_eg ah_econ ah_edeck") + Q("e", "cell"),
 "9.4": W("ah_fmass ah_fsame ah_fgas ah_fmin ah_fdeck") + Q("e", "melt prod")}
FRQC = [{"ak_weak": "8.4", "ak_cell": "9.3"}, {"ak_eq": "7.1", "ak_ther": "9.2"}, {"ak_kin": "5.1", "ak_cal": "6.1"}, {"ak_ksp": "7.3", "ak_ions": "4.1"}, {"ak_imf": "3.1", "ak_coul": "2.1"}, {"ak_beer": "3.4", "ak_redox": "4.3"}, {"ak_pes": "1.3", "ak_lewis": "2.4"}]
CHEE = {
 "1.1": CHA + W("z_chatom_multi z_match_chconf"), "1.2": CHP, "1.3": CHB + W("z_chbond_multi z_match_chbond z_match_chname"), "1.4": CHR + W("z_cheq_multi"), "1.5": CHS + W("z_chsol_multi"),
 "2.1": CHM + W("z_chreact_multi z_chacid_multi z_match_chtriv"), "2.2": CHN + W("z_choxide_multi z_match_chgas z_match_chion"), "2.3": CHX + W("z_chred_multi z_match_chox z_match_chtype"), "2.4": CHE + W("z_match_chel"),
 "3.1": CHH + W("z_chiso_multi z_match_chgen"), "3.2": CHO + W("z_chorg_multi z_match_chclass"), "3.3": CHZ + W("z_match_chorgn"), "3.4": CHV,
 "4.1": CHC + W("z_chmole_multi z_match_chM z_match_chcalc"), "4.2": CHW, "4.3": CHY}
# AP Biology: l + topic + name, and a few trilingual templates that fit the level.
l_ = lambda t, x: [f"l{t}_{n}" for n in x.split()]
BIOA = {
 "1.1": l_("11", "prop deck fact ph ph conc conc heat lab"), "1.2": l_("12", "class term deck fact water water test") + W("bc_mol"), "1.3": l_("13", "rgroup strand strand chg chg level deck fact"),
 "2.1": l_("21", "deck fact sav sav lab err") + W("bc_org bc_mag"), "2.2": l_("22", "pass term deck fact fluid layer lab err"), "2.3": l_("23", "type deck fact dir pump sat lab"), "2.4": l_("24", "solute solute sum sum dir core deck fact lab") + W("bm_osm"), "2.5": l_("25", "ph why deck fact fold err pct"),
 "3.1": l_("31", "term deck fact inh energy temp rates lab"), "3.2": l_("32", "stage deck fact calvin net limit color rates err lab"), "3.3": l_("33", "stage deck fact count yield meter poison rates err lab"),
 "4.1": l_("41", "stage dist lig term deck fact amp logic err lab"), "4.2": l_("42", "type term deck fact loop diab gluc rates err"), "4.3": l_("43", "phase deck fact num time time err lab") + W("bd_mm bd_chr"), "4.4": l_("44", "term check deck fact flow grow len err lab"),
 "5.1": l_("51", "when deck fact combo num nond cross err lab") + W("bd_dna bd_gam"), "5.2": l_("52", "deck fact prod prod chi chi kids") + W("bg_mono bg_who bg_di bg_gam"), "5.3": l_("53", "type deck fact link link map epi") + W("bg_inc bg_blood bg_sex"), "5.4": l_("54", "kary str num deck fact sexn err lab"),
 "6.1": l_("61", "term deck fact ms time primer"), "6.2": l_("62", "term deck fact rna rna exon alt err lab"), "6.3": l_("63", "trans trans len anti term deck fact lab"), "6.4": l_("64", "lac trp level term del deck fact err lab"), "6.5": l_("65", "class frame seq hgt deck fact err lab"), "6.6": l_("66", "cut pcr who plate term deck fact"),
 "7.1": l_("71", "hw hw count deck fact type fit relf err lab"), "7.2": l_("72", "kind term deck fact half aa layer err pct"), "7.3": l_("73", "table tree tree dist clock deck fact"), "7.4": l_("74", "bar type term deck fact poly cross err"),
 "8.1": l_("81", "deck fact npp eff budget endo lab err"), "8.2": l_("82", "log log bd exp dens rk deck fact mark err lab"), "8.3": l_("83", "int sign simp deck fact web err lab"), "8.4": l_("84", "even simp2 deck fact cause pct area err lab") + W("bo_acc")}
FRQBI = [{"bq_enz": "3.1", "bq_cycle": "4.4", "bq_lac": "6.4", "bq_resp": "3.3", "bq_sig": "4.1", "bq_root": "8.3"}, {"br_rep": "8.2", "br_osm": "2.4", "br_light": "3.2", "br_mut": "6.5", "br_salt": "2.4", "br_temp": "3.1"},
 {"bs_perm": "2.2", "bs_selec": "7.1", "bs_auxin": "4.1", "bs_niche": "8.3", "bs_decomp": "8.1", "bs_bact": "7.1", "bs_pcrq": "6.6", "bs_ferm": "3.3", "bs_behav": "7.1", "bs_pred": "8.3"}, {"bt_fever": "4.2", "bt_mito": "5.3", "bt_frog": "7.4", "bt_cf": "2.3", "bt_epig": "6.4", "bt_sickle": "6.5", "bt_ozone": "8.3", "bt_polyp": "7.4", "bt_wolf": "8.3", "bt_plant": "3.2"},
 {"bu_dna": "5.1", "bu_web": "8.1", "bu_osm": "2.4", "bu_tree": "7.3", "bu_energy": "3.1", "bu_path": "4.1"}, {"bv_hw": "7.1", "bv_prom": "6.4", "bv_link": "5.3", "bv_inh": "3.1", "bv_aa": "7.2", "bv_pop": "8.2"}]
def pre(p, names):
    """Names with a common beginning; "sum*2" comes twice as often."""
    xs = [(x.split("*") + ["1"])[:2] for x in names.split()]; return [f"{p}_{x}" for k in range(1, 4) for x, n in xs if int(n) >= k]
# Economics: unit 1 is shared by the two courses.
ECMI = {
 "1.1": pre("e11", "terms sets deck facts point curve shift sys"), "1.2": pre("e12", "next cash college line table shape ca_out ca_in oc terms gain deck facts"), "1.3": pre("m13", "net mbmc mu rule need bundle deck facts"),
 "2.1": pre("m21", "ped dq mid rev data cross inc sup line deck facts"), "2.2": pre("ed", "one two cause eq gap graph curve") + pre("m22", "cs list sell graph graph dir off deck facts"), "2.3": pre("m23", "ctrl bind dwl tax who share deck facts"), "2.4": pre("m24", "imp tariff who graph deck facts"),
 "3.1": pre("m31", "mp dim back scale rel deck facts"), "3.2": pre("m32", "read link mp change graph lr eco deck facts"), "3.3": pre("m33", "table profit shut lr graph deck facts"),
 "4.1": pre("m41", "lin mr max graph event deck facts"), "4.2": pre("m42", "perf group list elast sets deck facts"), "4.3": pre("m43", "type profit cap lr graph deck facts"), "4.4": pre("m44", "dom nash best pris sub deck facts"),
 "5.1": pre("m51", "mrp hire shift mix need graph deck facts"), "5.2": pre("m52", "mfc hire lin graph min deck facts"),
 "6.1": pre("m61", "neg pos table sets fix coase graph deck facts"), "6.2": pre("m62", "type terms sum free lake deck facts"), "6.3": pre("m63", "tax bracket lorenz gini graph policy deck facts")}
FRQMI = [{"nl_mono": "4.1", "nl_comp": "3.3", "nl_labor": "5.1", "nl_mcomp": "4.3"}, {"ns_game": "4.4", "ns_tax": "2.3", "ns_gain": "1.2", "ns_trade": "2.4", "ns_util": "1.3", "ns_ctrl": "2.3"}, {"ns_ext": "6.1", "ns_monops": "5.2", "ns_elast": "2.1", "ns_public": "6.2"}]
ECMA = {
 "1.1": ECMI["1.1"], "1.2": ECMI["1.2"], "1.3": pre("ed", "one two cause eq gap graph curve deck facts"),
 "2.1": pre("a21", "sum find sets real defl value cap deck facts"), "2.2": pre("a22", "rate find type move nat table deck facts"), "2.3": pre("a23", "cpi rate basket real fisher who conv deck facts"), "2.4": pre("a24", "graph gap move table terms deck facts"),
 "3.1": pre("a31", "shift comp cause eff sum deck facts"), "3.2": pre("a32", "shift lras graph self long both eq deck facts"), "3.3": pre("a33", "mpc mult dy need bal round table deck facts"), "3.4": pre("a34", "tool eff plan bud sets stab deck facts"),
 "4.1": pre("a41", "mult dep sheet omo m sets shiftm deck facts"), "4.2": pre("a42", "shift curve graph table bond deck facts"), "4.3": pre("a43", "lim amp what chain size sets deck facts"), "4.4": pre("a44", "shift cause eq sav graph deck facts"),
 "5.1": pre("a51", "move curve graph num match deck facts"), "5.2": pre("a52", "move num part debt cause deck facts"), "5.3": pre("a53", "rate seventy prod sets pol show deck facts"),
 "6.1": pre("a61", "sets sum move pair diff deck facts"), "6.2": pre("a62", "conv inv app eff who pct deck facts"), "6.3": pre("a63", "shift chain eq graph other deck facts")}
FRQMA = [{"al_gap": "3.4", "al_mon": "4.3", "al_shock": "3.2", "al_fisc": "5.2"}, {"as_fx": "6.3", "as_bank": "4.1", "as_phil": "5.1", "as_gdp": "2.1", "as_bop": "6.1"}, {"as_loan": "4.4", "as_cpi": "2.3", "as_grow": "5.3", "as_unemp": "2.2", "as_mult": "3.3"}]
# Environmental science: some calculations come from the biology bank.
PSY = {
 "1.1": pre("y11", "term case*2 view*2 deck*2 fact corr trend"), "1.2": pre("y12", "term case*2 kind fine deck*2 fact expt trend"), "1.3": pre("y13", "term chem*2 body drug*2 case order deck*2 fact expt trend"), "1.4": pre("y14", "term case*2 lang tool split deck*2 fact expt trend"), "1.5": pre("y15", "term case*2 theory deck*2 fact hypno expt corr"), "1.6": pre("y16", "term case*2 fine weber order deck*2 fact expt trend"),
 "2.1": pre("y21", "term case*2 depth way deck*2 fact expt trend"), "2.2": pre("y22", "term case*2 fine deck*2 fact expt trend"), "2.3": pre("y23", "term kind*2 encode fine deck*2 fact expt serial"), "2.4": pre("y24", "term case*2 study fine deck*2 fact expt trend"), "2.5": pre("y25", "term case*2 view iq norm deck*2 fact expt corr"),
 "3.1": pre("y31", "term case*2 theme deck*2 fact corr trend"), "3.2": pre("y32", "term stage*2 case*2 who deck*2 fact order expt trend"), "3.3": pre("y33", "term case*2 morph phon fine deck*2 fact trend expt"), "3.4": pre("y34", "term parent eco erik*2 ident deck*2 fact corr order"), "3.5": pre("y35", "term case*2 parts*2 deck*2 fact curve expt"), "3.6": pre("y36", "term cons*2 sched*2 case*2 deck*2 fact num expt trend"), "3.7": pre("y37", "term case*2 kind deck*2 fact expt corr trend"),
 "4.1": pre("y41", "term case*2 attr*2 deck*2 fact corr expt"), "4.2": pre("y42", "term case*2 fine deck*2 fact expt trend"), "4.3": pre("y43", "term case*2 why deck*2 fact expt trend"), "4.4": pre("y44", "term def*2 theo*2 big*2 deck*2 fact corr"), "4.5": pre("y45", "term case*2 seek eat deck*2 fact trend expt"), "4.6": pre("y46", "term view case*2 deck*2 fact expt trend"),
 "5.1": pre("y51", "term case*2 cope deck*2 fact corr expt trend order"), "5.2": pre("y52", "term virtue*2 case*2 deck*2 fact corr expt trend"), "5.3": pre("y53", "term view*2 crit*2 deck*2 fact trend expt"), "5.4": pre("y54", "term case*2 symp*2 cause deck*2 fact trend"), "5.5": pre("y55", "term case*2 pers*2 cause cluster deck*2 fact trend"), "5.6": pre("y56", "term case*2 ther*2 eth deck*2 fact expt trend"),
 "6.1": pre("y61", "term kind*2 part*2 bias*2 deck*2 fact expt*2 corr order"), "6.2": pre("y62", "term samp*2 eth*2 fix*2 deck*2 fact expt"), "6.3": pre("y63", "term mid*2 out norm*2 scat*2 r eff*2 case deck*2 fact"),
}
FRQPSY = [{"zp_sleep": "1.5", "zp_crowd": "4.3", "zp_thank": "5.2", "zp_play": "3.4", "zp_phone": "6.1", "zp_case": "2.3", "zp_meta": "2.4", "zp_token": "3.6"}, {"ze_study": "2.4", "ze_audi": "4.3", "ze_preju": "4.2", "ze_child": "3.4", "ze_motiv": "4.5", "ze_night": "1.5", "ze_stress": "5.1", "ze_percep": "2.1"}]
ENV = {
 "1.1": pre("v11", "climate*2 who water deck fact rain"), "1.2": pre("v12", "term*2 dir cyc deck*2 fact budget resid trend"), "1.3": pre("v13", "level casc ten loss deck*2 fact mass") + W("l83_web"), "1.4": pre("v14", "npp bottle area light deck*2 fact comp trend lab"),
 "2.1": pre("v21", "serv*2 deck*2 fact value rich comp trend"), "2.2": pre("v22", "isl*2 rate area deck*2 fact term trend comp"), "2.3": pre("v23", "order type dist deck*2 fact tol cover trend lab"),
 "3.1": pre("v31", "rk*2 curve gen deck*2 fact life off trend comp"), "3.2": pre("v32", "rate seventy dens graph over limit deck*2 fact trend") + W("l82_mark"), "3.3": pre("v33", "rate mig stage age tfr deck*2 fact term comp trend"),
 "4.1": pre("v41", "bound*2 deck*2 fact speed rich comp trend"), "4.2": pre("v42", "text pct eros perm hor order deck*2 fact trend lab"), "4.3": pre("v43", "layer order deck*2 fact gas lapse profile albedo trend comp"), "4.4": pre("v44", "grad rain disch effect deck*2 fact trend comp"), "4.5": pre("v45", "phase*2 order deck*2 fact index fish table trend comp"),
 "5.1": pre("v51", "soil*2 green deck*2 fact feed yield fert trend comp"), "5.2": pre("v52", "kind*2 deck*2 fact need aqui salt trend comp"), "5.3": pre("v53", "ipm kill order deck*2 fact resist half cost trend lab comp"), "5.4": pre("v54", "term*2 deck*2 fact grade waste recyc last trend comp"), "5.5": pre("v55", "run deck*2 fact runoff foot grow trend comp"), "5.6": pre("v56", "deck*2 fact sus msy rot loss trend comp"),
 "6.1": pre("v61", "order renew deck*2 fact eff mass trend comp"), "6.2": pre("v62", "half safe order deck*2 fact trend comp power"), "6.3": pre("v63", "kind deck*2 fact panel pay trend comp lab"), "6.4": pre("v64", "deck*2 fact cube cap trend comp lab"), "6.5": pre("v65", "scale deck*2 fact kwh led mpg trend comp"), "6.6": pre("v66", "kind*2 deck*2 fact hydro bio trend comp"),
 "7.1": pre("v71", "prim dev order deck*2 fact ctrl emit ppm trend comp"), "7.2": pre("v72", "prof*2 order deck*2 fact conc rate trend comp"), "7.3": pre("v73", "src*2 deck*2 fact db vent radon trend comp"), "7.4": pre("v74", "ph eff order deck*2 fact sulf trend comp lab"),
 "8.1": pre("v81", "order point deck*2 fact bod load sag trend comp lab"), "8.2": pre("v82", "deck*2 fact mag*2 ld curve trend comp"), "8.3": pre("v83", "r part deck*2 fact share life trend comp"), "8.4": pre("v84", "order stage*2 path deck*2 fact rem size trend comp"),
 "9.1": pre("v91", "order where deck*2 fact du uv trend comp"), "9.2": pre("v92", "gas fb order deck*2 fact gwp carb sea trend comp"), "9.3": pre("v93", "order deck*2 fact ph grow reef trend comp lab"), "9.4": pre("v94", "hippco*2 risk order deck*2 fact frag spread rate trend comp") + W("l84_pct")}
FRQEN = [{"zi_soil": "4.2", "zi_algae": "8.1", "zi_salt": "5.2", "zi_roof": "5.5", "zi_acid": "7.4", "zi_insul": "6.5", "zi_tox": "8.2", "zi_comp": "8.3"}, {"zd_dead": "8.1", "zd_pop": "3.3", "zd_fish": "5.6", "zd_smog": "7.1", "zd_elec": "6.4", "zd_reef": "9.3", "zd_well": "5.2", "zd_forest": "9.4"},
 {"zc_solar": "6.3", "zc_coal": "7.4", "zc_lot": "5.5", "zc_cars": "6.5", "zc_meat": "5.1", "zc_fill": "8.3", "zc_wind": "6.4", "zc_sew": "8.4"}]
# Biology: a letter for the unit, then the names of its templates. Everything is trilingual.
BIO = {
 "1.1": W("bc_org bc_mol bc_memb bc_king bc_level bc_true bc_deck bc_mag bc_sv"), "1.2": W("bm_proc bm_enz bm_stage bm_true bm_deck bm_atp bm_osm bm_rate"), "1.3": W("bd_ph bd_emb bd_mm bd_rep bd_true bd_deck bd_chr bd_num bd_dna bd_gam"),
 "2.1": W("bp_tis bp_flow bp_div bp_fam bp_mono bp_true bp_deck bp_trans"), "2.2": W("ba_cls ba_vert ba_feat ba_par ba_part ba_ord ba_met ba_deck ba_leg ba_pulse"), "2.3": W("bh_horm bh_vit bh_org bh_nerv bh_bone bh_sys bh_blood bh_true bh_deck bh_group bh_card bh_food"),
 "3.1": W("bg_term bg_true bg_mono bg_who bg_di bg_gam bg_gamlist bg_inc bg_blood bg_sex"), "3.2": W("bn_term bn_mut bn_acid bn_true bn_comp bn_charg bn_len"), "3.3": W("be_term be_evid be_sci be_sel be_true be_deck be_hw"), "3.4": W("bs_term bs_cent bs_anc bs_meth bs_true bs_deck bs_yield bs_inb"),
 "4.1": W("bk_term bk_rel bk_relx bk_role bk_fact bk_true bk_chain bk_ten bk_pop"), "4.2": W("bo_term bo_matter bo_cycle bo_res bo_true bo_deck bo_co2 bo_acc"), "4.3": W("bz_res bz_zone bz_group bz_red bz_true bz_deck bz_num")}
BIOZ = {"1.1": W("z_bcell_multi z_match_bcell"), "1.2": W("z_bcell2_multi"), "2.1": W("z_borg_multi"), "2.2": W("z_match_bset"), "2.3": W("z_borg2_multi z_match_borg"), "3.1": W("z_bgen2_multi"), "3.2": W("z_match_bgen"), "3.3": W("z_bgen_multi"), "4.1": W("z_beco_multi z_match_beco"), "4.2": W("z_beco2_multi")}
BIOE = {t: BIO[t] + BIOZ.get(t, []) for t in BIO}
# ЕНТ Geography, by the 2026 specification.
GEO = {
 "1.1": pre("gg11", "term*2 case*2 who*2 time src true*2 deck*2 erat mean poll"), "1.2": pre("gg12", "term*2 dist*2 back find name area detail merid time*2 lon az*2 backaz hill abs slope antip pol iso cls size way deck*2"), "1.3": pre("gg13", "term*2 case*2 model*2 data true*2 deck*2 pix wide change speed buf cell sel"),
 "2.1": pre("gg21", "term*2 rock*2 force form*2 fold plat bound min peak high volc ord true*2 deck*2 geo plate sedi range bars"), "2.2": pre("gg22", "term*2 gas belt*2 cyc wind dev true*2 deck*2 lapse*2 height press hum moist sun clim*2 ampl south rose"), "2.3": pre("gg23", "term*2 ocean cur*2 lake feed len sal strait true*2 deck*2 fall slope flow salt time dens year bal"),
 "2.4": pre("gg24", "term*2 plant*2 anim*2 cont soil*2 ord true*2 deck*2 pyr forest wash dens tab"), "2.5": pre("gg25", "term*2 law*2 rhythm kind lead ord true*2 deck*2 snow belt plough shift slope"), "2.6": pre("gg26", "term*2 good*2 src green case*2 ord true*2 deck*2 mac sum drip waste car tree tab foot"),
 "3.1": pre("gg31", "term*2 lang rel grow dens urb rank mig*2 true*2 deck*2 den*2 nat*2 abs urbn total dep pyr*2 dbl"), "3.2": pre("gg32", "term*2 kind*2 min use*2 res*2 basin rec true*2 deck*2 years*2 cap comp unemp land prod"), "3.3": pre("gg33", "term*2 sec fact*2 pow crop cult tr true*2 deck*2 yield*2 turn metal ship kwh struct*2 milk"), "3.4": pre("gg34", "term*2 org*2 type tnc ord case*2 true*2 deck*2 pc*2 bal*2 quota grow tar rank share ppp"),
 "4.1": pre("gg41", "term*2 cap*2 form*2 unit*2 pos near area*2 true*2 deck*2 zone mile times hours ext shar"), "4.2": pre("gg42", "eur*2 asia*2 afr*2 ame*2 pop lat reg*2 ord true*2 deck*2 dens part grow who trade"), "4.3": pre("gg43", "term*2 kind*2 dev meth*2 ind true*2 deck*2 pc*2 sum fast life pp doc who gap"), "4.4": pre("gg44", "term*2 sci*2 hq*2 org*2 veto way*2 kz true*2 deck*2 sc two mil mid bord det"), "4.5": pre("gg45", "term*2 kind*2 sdg*2 prob*2 co2 chain true*2 deck*2 cut pp hung feed dbl lamp sand plan"),
 "5.1": pre("gg51", "form*2 peak high riv lake bas*2 bio*2 park*2 res ore*2 unes zone true*2 deck*2 part diff warm lev clim*2 ice map"), "5.2": pre("gg52", "cen*2 area pop eth lat bord city*2 crop pow sez term*2 hist true*2 deck*2 dens*2 wheat oil urb rail time grow")}
GEOZ = {"1.1": W("z_gmet_multi z_match_gone"), "1.2": W("z_gmap_multi z_match_gwho"), "2.1": W("z_gnat_multi z_match_gtwo"), "2.3": W("z_glit_multi"), "2.4": W("z_gbio_multi"), "2.6": W("z_geco_multi"), "3.1": W("z_gsoc_multi z_match_gsoc"), "3.3": W("z_gsec_multi"), "4.1": W("z_gwor_multi z_match_gcap"), "4.2": W("z_greg_multi z_match_gset"), "5.1": W("z_gkaz_multi z_match_gkaz"), "5.2": W("z_gkas_multi")}
GEOE = {t: GEO[t] + GEOZ.get(t, []) for t in GEO}
# ЕНТ Informatics, by the 2026 specification.
INF = {
 "1.1": pre("ia", "term*2 io vol part true*2 deck*2 fast clock op copy*2 photo bus fit"), "1.2": pre("ib", "term*2 prot true*2 deck*2 time kb valid bad net hosts cable url build mail"), "1.3": pre("ic", "term*2 set fac true*2 deck*2 caesar count brute bits strong key"),
 "2.1": pre("ja", "unit cmp text recode img*2 depth sound hart min code fano pack kind true*2 deck*2"), "2.2": pre("jb", "to2 from2 to8 from8 2to8 add add16 ones len cmp base digits shift frac rom"), "2.3": pre("jc", "val count table law num int say gate bits term prop who"),
 "3.1": pre("ka", "div expr str swap input if ifrev cond digit name print func bool time term true err"), "3.2": pre("kb", "sum count range while digits nest break if prod gcd step inf which true"), "3.3": pre("kc", "slice meth sloop list lget lloop 2d comp sort alias dict split pick true"), "3.4": pre("kd", "call args scope none rec formula recprint calls digits gcd true1 what term true"), "3.5": pre("ke", "read write mode sort swaps comp bin adj path ways graph term true"),
 "4.1": pre("la", "kind*2 ext mask path term*2 deck*2 true*2"), "5.1": pre("ma", "filter who sort key type rel two size term true deck*2"), "5.2": pre("mb", "cnt who agg group which like join change term true"), "5.3": pre("na", "term*2 true*2 deck*2 even profit model iot print solid"),
 "6.1": pre("nb", "val copy copyval if cif range miss price ref term true deck*2"), "6.2": pre("nc", "tag css true deck*2 rgb table link box rule list valid")}
INFZ = {"1.1": W("z_idev_multi z_idev2_multi z_match_idev"), "1.2": W("z_inet_multi z_match_inet"), "1.3": W("z_isec_multi z_isec2_multi z_match_isec"), "2.1": W("z_iinf_multi z_iunit_multi"), "2.2": W("z_ibase_multi z_match_ibase"), "2.3": W("z_ilog_multi z_match_ilog"), "3.1": W("z_ipy_multi z_ibool_multi z_match_ipy"), "3.2": W("z_ipyb_multi z_match_iloop"), "3.3": W("z_ipyc_multi z_match_ilist"), "3.4": W("z_ipyd_multi"), "3.5": W("z_ipye_multi z_match_igr"), "4.1": W("z_isoft_multi z_isoft2_multi z_match_isoft z_match_iext"), "5.1": W("z_idb_multi z_match_idb z_match_iset"), "5.2": W("z_isql_multi z_match_isql"), "5.3": W("z_inew_multi z_match_inew"), "6.1": W("z_itab_multi z_match_itab z_match_iform"), "6.2": W("z_iweb_multi z_match_iweb")}
INFE = {t: INF[t] + INFZ[t] for t in INF}
# The four kinds of free-response tasks of AP Physics 1, in the order of the exam.
PHYF = [{"r_f_math1": "4.3", "r_f_math2": "3.3", "r_f_math3": "5.2"}, {"r_f_rep1": "1.3", "r_f_rep2": "7.3", "r_f_rep3": "4.2"}, {"r_f_lab1": "7.2", "r_f_lab2": "2.4", "r_f_lab3": "2.3"}, {"r_f_qual1": "6.3", "r_f_qual2": "4.1", "r_f_qual3": "8.2", "r_f_qual4": "6.4"}]

# SAT Reading and Writing.
SATV = {
 "1.1": W("rw_word1 rw_word2 rw_word3 rw_mean1 rw_mean2 rw_mean3"), "1.2": W("rc_struct1 rc_struct2 rc_struct3 rc_aim1 rc_aim2 rc_aim3 rc_role1 rc_role2 rc_role3"), "1.3": W("rx_resp1 rx_resp2 rx_resp3 rx_both1 rx_both2 rx_both3 rx_does1 rx_does2 rx_does3 rx_more rx_cond rx_third"),
 "2.1": W("rc_main1 rc_main2 rc_main3 rc_detail1 rc_detail2 rc_detail3"), "2.2": W("rv_claim1 rv_claim2 rv_claim3 rv_quote1 rv_quote2 rv_quote3 rv_unquote1 rv_unquote2 rv_unquote3 rv_lot"), "2.3": W("rt_most rt_diff rt_except rt_trend rt_control"), "2.4": W("rv_infer1 rv_infer2 rv_infer3 rv_hours rv_date rv_third"),
 "3.1": W("rg_join1 rg_join2 rg_join3 rg_supp0 rg_supp1 rg_supp2 rg_intro rg_none rg_colon rg_series rg_adv rg_ask"), "3.2": W("rf_agree1 rf_agree2 rf_agree3 rf_form1 rf_form2 rf_form3 rf_own rf_mod2 rf_mod3 rf_thing"),
 "4.1": W("rw_link1 rw_link2 rw_link3"), "4.2": W("rn_note1 rn_note2 rn_note3 rn_pair")}
RWW = {"1.1": 9.5, "1.2": 3, "1.3": 1.5, "2.1": 3.5, "2.2": 3.5, "2.3": 3, "2.4": 3, "3.1": 7, "3.2": 7, "4.1": 5.5, "4.2": 5.5}

# languages: 0 English, 1 Russian, 2 Kazakh. `old` is the hand-written bank that is kept next to the generated one.
# A part of a mock: title, minutes, how many questions, {topic: weight}, extras.
def w(plan, **k): return {t: k.get("u" + t.split(".")[0], 1) for t in plan}
PHYM = {
 "1.1": W("mx_xt mx_vdisp mx_a2v mx_a2x mx_rest mx_vx mx_avg p_vt_area p_v2 p_up"), "1.2": W("mx_rvec mx_vecdisp mx_dot mx_cross mx_relv p_vec_sum p_vec_comp"), "1.3": W("mx_pr_v mx_pr_sym mx_pr_comp mx_pr_ratio p_proj_h p_proj_ang p_proj_top p_proj_speed"),
 "2.1": W("mx_Ft mx_Fvec mx_sym_at p_net2 p_two_blocks p_atwood p_fric_a p_fric_inc p_fric_static p_lift"), "2.2": W("mx_dr_vt mx_dr_a mx_dr_ratio mx_dr_eq mx_dr_exp mx_dr_idea"), "2.3": W("mx_ci_tot mx_ci_vt mx_ci_vert mx_ci_cone mx_ci_sym p_circ_ratio p_turn_mu p_bridge"), "2.4": W("mx_gr_in mx_gr_shell mx_gr_zero p_grav_ratio p_grav_g p_grav_h"),
 "3.1": W("mx_w_int mx_w_v mx_w_vec mx_w_spr mx_w_ke e_work_graph e_wke"), "3.2": W("mx_u_f mx_u_eq mx_u_int mx_u_speed mx_u_graph mx_u_grav e_cons e_cons_spring e_loop"), "3.3": W("mx_p_t mx_p_const mx_p_vec mx_p_drag e_power e_eff"),
 "4.1": W("mx_cm_pts mx_cm_xy mx_cm_rod mx_cm_v mx_cm_boat mx_cm_idea"), "4.2": W("mx_im_int mx_im_hit mx_im_vec mx_im_rocket k_imp k_bounce k_imp_graph"), "4.3": W("mx_co_sym mx_co_pend k_stick k_headon k_elastic k_swap k_2d k_recoil"),
 "5.1": W("mx_to_cross mx_to_I mx_to_sym r_torque r_tnet r_alpha r_drop r_rodpiv r_cable"), "5.2": W("mx_in_rod mx_in_which mx_in_sys r_points r_shape r_iratio r_ifind"), "5.3": W("mx_pa_shape mx_pa_rod mx_pa_sym mx_pa_two r_axis"),
 "6.1": W("r_rollv r_rollsplit r_rollh r_rolla r_race r_rollidea"), "6.2": W("mx_am_cross mx_am_dt mx_am_hit r_L r_Limp r_skater r_ldrop r_lchild r_lidea"), "6.3": W("mx_or_sym r_orbv r_kepler r_ellipse r_orbE r_orbidea r_orbnum"),
 "7.1": W("mx_sh_ode mx_sh_v mx_sh_part mx_sh_U o_eq o_graph o_spring o_energy o_where"), "7.2": W("mx_pp_gen mx_pp_rod mx_pp_sym mx_pp_tors mx_pp_ratio"),
}
FRQM = [{"mx_f_rod": "5.2", "mx_f_drag": "2.2"}, {"mx_f_U": "3.2", "r_f_rep1": "1.1"}, {"mx_f_lab": "7.2", "r_f_lab2": "7.1", "r_f_lab3": "2.1"}, {"mx_f_qual": "6.2", "r_f_qual2": "4.3"}]
PHY2 = {
 "1.1": W("t_kin t_kelvin pb_kavg pb_kU pb_kratio pb_krms pb_kidea"), "1.2": W("t_boyle t_isobar t_clap t_mend t_mol pb_gN pb_gratio pb_gbub pb_ggraph pb_gidea"), "1.3": W("t_heat t_mix t_melt pb_hcond pb_hgraph pb_hmetal pb_hidea"), "1.4": W("t_first t_isobar_work t_pv_graph t_proc pb_fcyc pb_fiso pb_fdu pb_fcool pb_fidea"), "1.5": W("pb_ecalc pb_etwo pb_emax pb_ewhich pb_eprob pb_eidea"),
 "2.1": W("q_coulomb q_coul_ratio q_contact q_count q_signs pb_cthree pb_cperp pb_cidea"), "2.2": W("q_field q_point q_dust q_mid pb_fzero pb_facc pb_fsum pb_eldeck"), "2.3": W("q_volt pb_vpoint pb_vtwo pb_vunif pb_vspeed pb_venergy pb_vcorn pb_videa"), "2.4": W("q_cap q_cap_ratio pb_cener pb_cplate pb_cbat pb_cdeck"),
 "3.1": W("i_ohm i_charge i_wire i_power i_graph i_heat pb_rratio pb_rkwh pb_ridea"), "3.2": W("i_conn i_mixed i_split i_emf pb_kjunc pb_kloop pb_kdrop pb_ktwo pb_kirdeck"), "3.3": W("pb_tau pb_rcend pb_rcbr pb_rcfrac pb_rcgraph pb_cconn pb_rcidea"),
 "4.1": W("pz_mwire pz_mratio pz_mtwo pz_mzero pz_mdir pz_msum pz_mdeck"), "4.2": W("b_amp b_lor b_radius b_float b_dir pz_frad pz_fsel pz_fang pz_fpair pz_fdir pz_fdeck"), "4.3": W("u_flux u_far u_rod u_graph u_lenz u_trans pz_irail pz_iloop pz_idir pz_iflux pz_ideck"),
 "5.1": W("g_mirror pz_otwo pz_orot pz_oimg pz_odeck"), "5.2": W("g_snell g_depth pz_rspd pz_rcrit pz_rslab pz_rbend pz_rdeck"), "5.3": W("g_lens g_image pz_lmirr pz_lmag pz_ldiv pz_lscr pz_ldeck"),
 "6.1": W("v_wave v_crest v_concept w_lam w_scale pw_wgraph pw_weq pw_wten pw_wint pw_wdeck"), "6.2": W("pw_dsrc pw_dspd pw_dwave pw_dlight pw_dcmp pw_ddeck"), "6.3": W("w_young w_path v_string pw_nbeat pw_npipe pw_nfilm pw_nsup pw_nyr pw_nsp pw_ndeck"), "6.4": W("w_grating w_order pw_fslit pw_fwid pw_frat pw_fline pw_fdeck"),
 "7.1": W("h_photon h_ein h_red h_stop h_graph h_what h_ratio h_power pw_hnum pw_hnph pw_hdeck"), "7.2": W("n_bohr n_level n_ion pw_blev pw_bdb pw_bhyd pw_bdeck"), "7.3": W("n_decay n_react n_half n_graph n_comp n_rays n_mass pw_xbind pw_xact pw_xdeck"), "7.4": W("pw_ggam pw_gtime pw_glen pw_gener pw_gadd pw_gdeck")}
PHEM = {
 "1.1": W("em_cnet em_cequil em_cpend em_cacc em_cvec q_coulomb q_coul_ratio q_contact q_count pb_cthree pb_cperp pb_cidea"), "1.2": W("em_frod em_fring em_farc em_fdisk em_ftotal em_fvary em_fline2 em_fdeck q_point pb_fzero pb_facc pb_fsum pb_eldeck"), "1.3": W("em_xflat em_xcube em_xpoint em_xhemi em_xint em_xnet em_xvec em_xdeck"), "1.4": W("em_gsph em_gline em_gcylin em_gplanes em_gshell em_gvary em_gvnum em_gslab em_gtwo em_genc em_gdeck"),
 "2.1": W("em_upair em_usys em_usq em_uclose em_ufly em_ushare em_uwork em_uforce em_udeck q_volt pb_vspeed pb_venergy"), "2.2": W("em_vder em_vpart em_vint em_vring em_varc em_vln em_vball em_vzero em_vgraph em_vdeck pb_vpoint pb_vtwo pb_vcorn"), "2.3": W("em_qgap em_qwork em_qmap em_qlin em_qcirc em_qaxis em_qaccel em_qdeck pb_vunif pb_videa"),
 "3.1": W("em_kcav em_kshare em_kregion em_ksurf em_kbreak em_kgap em_kdeck"), "3.2": W("em_csphere em_ccyl em_cnetw em_cjoin em_cdens em_cforce em_cpull em_cideas q_cap q_cap_ratio pb_cener pb_cplate pb_cconn"), "3.3": W("em_dins em_dpart em_dout em_dfind em_dbound em_dmax em_dcalc em_ddeck pb_cbat"),
 "4.1": W("em_rdens em_rfield em_rdrift em_rdqdt em_rint em_rjr em_rvary em_rseries em_rdeck i_wire i_power pb_rratio pb_rkwh pb_ridea"), "4.2": W("em_nloops em_nmaxp em_nbridge em_nmeter em_ntwor em_ncut em_ndeck i_mixed i_split i_emf pb_kjunc pb_kloop pb_kdrop pb_ktwo pb_kirdeck"), "4.3": W("em_tform em_tlog em_tnow em_theat em_ttwo em_tgraph em_tdeck pb_tau pb_rcend pb_rcbr pb_rcfrac pb_rcidea"),
 "5.1": W("em_bcross em_btorq em_bturn em_bfint em_bbent em_bhall em_bspir em_bdeck b_radius pz_frad pz_fsel pz_fang pz_fpair pz_fdir pz_fdeck"), "5.2": W("em_sloop em_stwoarc em_saxis em_sfin em_spoly em_sdir em_sbx em_sdeck pz_mtwo pz_mzero"), "5.3": W("em_athick em_acirc em_anon em_acoax em_asol em_ator em_ahol em_arat em_asheet em_adeck pz_mwire pz_mratio pz_mdir"),
 "6.1": W("em_iphi em_ibt em_iwire em_icoil em_icharge em_ifield em_islow em_iterm em_irot em_iexp em_ideck u_rod u_graph pz_irail pz_iloop pz_idir"), "6.2": W("em_lsol em_leps em_lpoly em_lener em_lflux em_lmut em_lgraph em_ldens em_ldeck"), "6.3": W("em_otau em_onow em_oform em_otwo em_ofreq em_oshare em_olog em_ograph em_odeck")}
FRQE = [{"em_p_ball": "1.4", "em_p_rod": "1.2", "em_p_coax": "5.3"}, {"em_p_slow": "6.1", "em_p_lr": "6.3", "em_p_ring": "2.2"}, {"em_p_film": "3.3", "em_p_sol": "5.3", "pq_rcl": "4.3", "pq_emf": "4.2"}, {"em_p_slab": "3.3", "em_p_fall": "6.1", "em_p_shell": "3.1"}]
TMUA = {
 "1.1": W("tm_discrange tm_always tm_minexp tm_expquad tm_logbase tm_remfac tm_intcount tm_symm tm_modcount tm_fshift tm_quadsq polyzero remainder expineq expeq2 logeq2 vieta"),
 "1.2": W("tm_tele tm_geoap tm_infcond tm_infsq tm_period tm_sumnot tm_apmax tm_bincoef tm_sigma arith_sum geo_sum geo_inf sn_to_an arith_prop"),
 "1.3": W("tm_trcount tm_trquad tm_trmax tm_trgiven tm_triarea tm_segment tm_trjoint lawcos lawsin pc_trig_count pc_trig_quad"),
 "1.4": W("tm_tantri tm_incr tm_cubroots tm_selfint tm_areatwo tm_areacub tm_trap tm_optrect tm_fracpow tm_minfrac extrema maxseg tan_slope defint"),
 "1.5": W("tm_transf tm_linepar tm_circdist tm_circaxes tm_circtouch tm_sinline tm_reflect tm_region tm_mindist tm_root line_circle circ_gen"),
 "2.1": W("tl_neg tl_neg2 tl_neg3 tl_contra tl_truth tl_only tl_cards tl_quant tl_liars tl_boxes tl_andor"),
 "2.2": W("tn_cond tn_int tn_geom tn_which tn_quad tn_three tn_words"),
 "2.3": W("tr_line tr_why tr_sol tr_step"),
 "2.4": W("tp_counter tp_poly tp_must tp_real tp_order tp_assume tp_remain tp_conj tp_method")}
FRQ2 = [{"pq_gas": "1.4", "pq_rc": "3.3", "pq_beam": "4.2"}, {"pq_pv": "1.4", "pq_lev": "7.2", "pq_wave": "6.3"}, {"pq_snell": "5.2", "pq_emf": "3.2", "pq_rcl": "3.3"}, {"pq_rail": "4.3", "pq_cap": "2.4", "pq_slit": "6.3"}]
ESAT = {
 "1.1": W("es_fraceq es_subject es_quadseq es_ineqq lin_frac lin_none literal perp line_tri sys_sub sys_word sys_mix ineq_int sqbin factor2 ratsimp fracadd complsq quadroots quadirr rateq linquad radeq fn_param quadval"), "1.2": W("es_rectdiag es_sector es_cubediag es_triarea es_inscribed es_simsol trap_area cyl_vol sphere pyr_vol scale_area shaded fill_cyl ang_iso ang_alg poly_ang similar pyth_irr sohcah elev t3060 inscr tangent chord"),
 "1.3": W("es_bag es_bagback es_meanx es_venn es_hist meanmiss freqmean combmean meanrem outlier twoway dice relfreq orprob indep noreplace"), "1.4": W("es_chainratio es_twospeed es_mixpct powpow ratexp radsum radrat ratio3 mapscale twostep invprop pct_rev pct_two pct_ofpct es_std es_recurd es_prop es_bounds es_hcf es_chg"),
 "2.1": W("vieta disc discpar polyzero remainder logval logsum logeq logeq2 logbase expeq expeq2 arith_n arith_d arith_sum arith_prop geo_n geo_sum geo_inf sn_to_an recur tm_discrange tm_sigma tm_bincoef"), "2.2": W("circ_eq circ_gen tangent line_circle dist midpoint lawcos lawsin trigval doubleang pythid rad_deg pc_trig_count pc_trig_quad tm_triarea tm_segment tm_trquad"),
 "2.3": W("der_poly der_rule tan_slope extrema maxseg antider antipoint defint area_par tm_incr tm_cubroots tm_areatwo tm_areacub tm_trap tm_fracpow tm_optrect"), "2.4": W("vertex quadmin shift compose inverse domain oddval tm_transf tm_modcount tm_reflect tm_sinline tm_fshift tm_symm tm_region"),
 "3.1": W("p_avg_v p_disp_dist p_acc p_v2 p_vt_area p_xt_parts p_f_ma p_net2 p_third p_lift p_two_blocks p_fric_a p_spring_hang p_spring_graph e_work e_work_graph e_ke e_pe e_wke e_cons e_loss e_power e_eff k_mom k_imp k_bounce k_imp_graph k_recoil k_stick k_headon es_motor es_bounce es_stop es_trip es_spring2 es_drag es_explode es_mech_deck"),
 "3.2": W("i_ohm i_charge i_conn i_mixed i_split i_power i_heat i_graph q_signs q_volt b_amp b_dir b_zero u_trans es_three es_transf es_heater es_cost es_force_wire es_el_deck"), "3.3": W("v_wave v_crest v_concept g_mirror w_scale w_name es_echo es_depth es_crests es_em es_wave_deck"),
 "3.4": W("t_heat t_mix t_melt t_boyle t_kelvin f_rho f_press f_hydro n_comp n_decay n_react n_half n_graph n_rays n_charge es_count es_two_iso es_alloy es_bubble es_chain es_matter_deck"),
 "4.1": Q("a", "parts ion outer iso_e mean isotope find") + Q("p", "find place trend order oxide percent") + Q("b", "type which row lattice formula deck") + ["es_ch_atom"], "4.2": Q("c", "M N V nm atoms which deck") + Q("w", "el most emp hyd ore") + Q("y", "coef mass yield imp lim gasvol") + Q("s", "c dil dilc") + ["es_ch_gas"],
 "4.3": Q("s", "neut ph solub strong ions ppt ionic deck") + Q("x", "on which half agent is coef role deck") + Q("e", "prod which melt amt deck") + Q("m", "act disp acid h2") + Q("l", "sep deck") + ["qn_test", "es_ch_acid"], "4.4": Q("r", "rate lech press heat bond true") + ["es_ch_rate"],
 "4.5": Q("h", "class iso burn carb deck") + Q("o", "class group name") + Q("m", "iron get deck") + ["es_ch_org"],
 "5.1": W("bc_org bc_mol bc_memb bc_level bc_true bc_mag bc_sv bm_proc bm_enz bm_true bm_osm bm_rate es_d_cell es_d_met es_bio_cell"), "5.2": W("bd_ph bd_mm bd_rep bd_true bd_chr bd_num bd_dna bd_gam bg_term bg_true bg_mono bg_who bg_inc bg_sex bg_blood bn_term bn_mut bn_acid bn_true bn_comp bn_charg bn_len be_term be_sel be_true es_d_div es_bio_gene"),
 "5.3": W("bh_horm bh_vit bh_org bh_nerv bh_sys bh_blood bh_true bh_card bh_food ba_feat ba_pulse es_d_man"), "5.4": W("bp_tis bp_flow bp_true bp_trans bk_term bk_rel bk_relx bk_role bk_fact bk_true bk_chain bk_ten bk_pop bo_cycle bo_co2 bo_acc es_d_plant es_d_sph")}
# ---- AP Computer Science A ----
CSA = {
    "1.1": pre("j11", "type trace*2 concat*2 print swap decl esc deck facts"), "1.2": pre("j12", "int*2 mix*2 cast*2 comp digit avg round time neg over deck facts"), "1.3": pre("j13", "sub*2 idx nest cmp eq imm len pick*2 exc deck facts"), "1.4": pre("j14", "eval*2 rand range*2 rdbl prob form*2 type deck facts"), "1.5": pre("j15", "sig*2 nest*2 order obj alias*2 null deck facts"),
    "2.1": pre("j21", "pick*2 two morgan*2 words count short*2 const deck facts"), "2.2": pre("j22", "chain*2 sep*2 mod nest brace max same*2 test str ret deck facts"), "2.3": pre("j23", "trace*3 count digits*2 out inf cond gcd first deck facts"), "2.4": pre("j24", "sum*2 out times*2 str*2 conv what*2 find deck facts"), "2.5": pre("j25", "count*3 tri*2 pick sum*2 str grow deck facts"),
    "3.1": pre("j31", "pick*2 two default*2 shadow call*2 guard ref deck facts"), "3.2": pre("j32", "trace*2 pick*2 value*2 obj str head*2 self deck facts"), "3.3": pre("j33", "private*2 block*2 hide*2 where*2 same deck facts"), "3.4": pre("j34", "count*2 mix*2 call*2 ctx id choose deck facts"),
    "4.1": pre("j41", "access loop*2 shift*2 pick*2 bounds each alias str deck facts"), "4.2": pre("j42", "ops*2 ret*2 loop*2 type pick*2 obj deck facts"), "4.3": pre("j43", "access sum*2 order*2 fill pick*2 change deck facts"), "4.4": pre("j44", "bin*2 pass*2 lin steps count merge deck facts"), "4.5": pre("j45", "ret*3 out*2 str calls base*2 arr deck facts"), "4.6": pre("j46", "sum*2 mix*2 line*2 split*2 type pick data deck facts")}
FRQCSA = [{"qa_goal": "2.3", "qa_game": "2.4", "qa_num": "2.4", "qa_ticket": "2.2"}, {"qb_printer": "3.2", "qb_streak": "3.2", "qb_lock": "3.1", "qb_card": "3.1"}, {"qc_avg": "4.2", "qc_remove": "4.2", "qc_best": "4.2", "qc_new": "4.2"}, {"qd_row": "4.3", "qd_count": "4.3", "qd_near": "4.3", "qd_change": "4.3"}]
# ---- AP Computer Science Principles ----
CSP = {
    "1.1": pre("cs11", "deck term set who fact two"), "1.2": pre("cs12", "aim io ev deck term phase fact two"), "1.3": pre("cs13", "kind ex test*2 fix got*2 why set*2 over*2 deck fact two"),
    "2.1": pre("cs21", "to from order bits more max shift add odd samp deck term fact two"), "2.2": pre("cs22", "rle unrle best*2 pct*2 key*2 when deck fact two"), "2.3": pre("cs23", "filter*2 ask meta cor clean join read*2 deck term fact two"),
    "3.1": pre("cp31", "seq*2 swap*2 swapq expr*2 mod*2 left what*2 form*2 type back*2 ord eq_two deck fact two"), "3.2": pre("cp32", "idx*2 nest ops*2 len swap*2 copy*2 err sub*2 conc*2 take*2 trace*2 same_two deck fact two"), "3.3": pre("cp33", "if*2 chain*2 over*2 range*2 not*2 bool*2 which*2 rule*2 miss eq_two deck fact two"),
    "3.4": pre("cp34", "bot*2 goal can rep*2 until*2 times*2 each*2 idx change*2 what*2 miss inf digit nest*2 fix same_two deck fact two"), "3.5": pre("cp35", "call*2 cond*2 early*2 what*2 use api bot*2 disp*2 body deck term fact two"), "3.6": pre("cp36", "rng*2 make*2 prob*2 sim*2 two_rnd*2 elem*2 sum loop*2 part deck fact two"), "3.7": pre("cp37", "bin dbl path*2 sorted*2 kind reason_two table count*2 which deck fact two"),
    "4.1": pre("cs41", "deck term set band*2 pack*2 mix addr fact two"), "4.2": pre("cs42", "cut*2 short*2 path*2 fail*2 weak*2 add count*2 deck full fact two"), "4.3": pre("cs43", "best*2 seq*2 up*2 part dep*2 batch*2 deck set fact two"),
    "5.1": pre("cs51", "eff unex deck set fact*2 two*2"), "5.2": pre("cs52", "pct*2 cause help deck set fact two"), "5.3": pre("cs53", "rate*2 case deck fact two"), "5.4": pre("cs54", "rate vote deck set fact two"), "5.5": pre("cs55", "lic may which deck term fact*2 two*2"), "5.6": pre("cs56", "caes count att mfa mfk key deck*2 term set fact two")}
def share(plan, *units):
    """The share of each unit in the exam, divided between its topics."""
    us = [t.split(".")[0] for t in plan]; return {t: units[int(t.split(".")[0]) - 1] / us.count(t.split(".")[0]) for t in plan}
COURSES = {
 "sat-rw": dict(langs=[0], plan=SATV, old="sat_rw", parts=[("Reading and Writing, Module 1", 32, 27, RWW), ("Reading and Writing, Module 2", 32, 27, RWW)], bytopic=True),
 "sat-math": dict(langs=[0], plan=SATM, num=.25, old="sat_math", parts=[("Math, Module 1", 35, 22, w(SATM, u1=1.25, u2=2.1, u3=.45, u4=.7)), ("Math, Module 2", 35, 22, w(SATM, u1=1.25, u2=2.1, u3=.45, u4=.7))], up=True),
 "csca-math": dict(langs=[0], plan=CSCA, old="csca_math", parts=[("Mathematics (no calculator)", 60, 48, w(CSCA))]),
 "ent-math": dict(langs=[1, 2], plan=ENTM, old="ent_math", parts=[("Математика", 100, 40, w(ENTM))], ent=True),
 "ent-mathlit": dict(langs=[1, 2], plan=ENTL, old="ent_mathlit", parts=[("Математическая грамотность", 20, 10, w(ENTL))]),
 "ap-physics-1": dict(langs=[0], plan=PHY1, apart=True, parts=[("Section I, multiple choice", 80, 40, share(PHY1, 12, 20, 20, 12, 12, 6, 6, 12)), ("Section II, free response", 100, 4, None)], frq=PHYF),
 "ap-physics-c-mechanics": dict(langs=[0], plan=PHYM, apart=True, fresh=True, parts=[("Section I, multiple choice", 80, 40, share(PHYM, 12.5, 22.5, 20, 15, 12.5, 12.5, 12.5)), ("Section II, free response", 100, 4, None)], frq=FRQM),
 "ap-physics-c-electricity-and-magnetism": dict(langs=[0], plan=PHEM, apart=True, fresh=True, parts=[("Section I, multiple choice", 80, 40, share(PHEM, 20, 15, 12.5, 20, 17.5, 15)), ("Section II, free response", 100, 4, None)], frq=FRQE),
 "ap-chemistry": dict(langs=[0], plan=CHAP, apart=True, fresh=True, us=True, parts=[("Section I, multiple choice", 90, 60, share(CHAP, 8, 8, 18.5, 8, 8, 8, 8, 13, 8)), ("Section II, free response", 105, 7, None)], frq=FRQC),
 "ap-biology": dict(deck=0.3, langs=[0], plan=BIOA, apart=True, fresh=True, us=True, parts=[("Section I, multiple choice", 90, 60, share(BIOA, 9, 11, 13.5, 12, 9, 14, 17, 14.5)), ("Section II, free response", 90, 6, None)], frq=FRQBI),
 "ap-psychology": dict(deck=0.34, cap={"fact": 4, "term": 9, "trend": 8}, langs=[0], plan=PSY, apart=True, fresh=True, us=True, parts=[("Section I, multiple choice", 90, 75, share(PSY, 17.5, 17.5, 17.5, 17.5, 17.5, 12.5)), ("Section II, free response", 70, 2, None)], frq=FRQPSY),
 "ap-environmental-science": dict(deck=0.34, cap={"comp": 5, "trend": 8}, langs=[0], plan=ENV, apart=True, fresh=True, us=True, parts=[("Section I, multiple choice", 90, 80, share(ENV, 7, 7, 12.5, 12.5, 12.5, 12.5, 8.5, 8.5, 17.5)), ("Section II, free response", 70, 3, None)], frq=FRQEN),
 "ap-microeconomics": dict(deck=0.14, langs=[0], plan=ECMI, apart=True, fresh=True, us=True, n=5, parts=[("Section I, multiple choice", 70, 60, share(ECMI, 13.5, 22.5, 23.5, 18.5, 11.5, 10.5)), ("Section II, free response", 60, 3, None)], frq=FRQMI),
 "ap-macroeconomics": dict(deck=0.13, langs=[0], plan=ECMA, apart=True, fresh=True, us=True, n=5, parts=[("Section I, multiple choice", 70, 60, share(ECMA, 7.5, 14.5, 22, 20.5, 25, 11.5)), ("Section II, free response", 60, 3, None)], frq=FRQMA),
 "ap-computer-science-a": dict(deck=0.2, langs=[0], plan=CSA, apart=True, fresh=True, us=True, parts=[("Section I, multiple choice", 90, 42, share(CSA, 20, 30, 14, 35)), ("Section II, free response", 90, 4, None)], frq=FRQCSA),
 "ap-computer-science-principles": dict(deck=0.25, langs=[0], plan=CSP, apart=True, fresh=True, us=True, parts=[("Section I, multiple choice", 120, 70, csp_fr.mock), ("Section II, written response", 60, 2, None)], frq=csp_fr.FRQ),
 "ap-physics-2": dict(langs=[0], plan=PHY2, apart=True, fresh=True, parts=[("Section I, multiple choice", 80, 40, share(PHY2, 16.5, 16.5, 16.5, 11, 13.5, 13.5, 12.5)), ("Section II, free response", 100, 4, None)], frq=FRQ2),
 "csca-physics": dict(langs=[0], plan=PHYC, apart=True, parts=[("Physics", 60, 48, w(PHYC))]),
 "ent-physics": dict(langs=[1, 2], plan=PHYE, apart=True, parts=[("Физика", 100, 40, w(PHYE, u1=1.3))], ent=True, ctx={"y_road": "1.1", "y_sled": "1.2", "y_kettle": "2.3", "y_gas": "2.2", "y_circuit": "3.2", "y_pend": "4.1", "y_lens": "4.3", "y_decay": "5.2"}),
 "csca-chemistry": dict(langs=[0], plan=CHEC, apart=True, fresh=True, parts=[("Chemistry", 60, 48, w(CHEC))]),
 "ent-chemistry": dict(langs=[1, 2], plan=CHEE, apart=True, fresh=True, parts=[("Химия", 100, 40, w(CHEE))], ent=True, ctx={"y_salt": "1.5", "y_cyl": "4.1", "y_lime": "4.3", "y_hyd": "2.1", "y_elec": "2.4", "y_rate": "1.4", "y_fuel": "3.1", "y_vin": "3.3"}),
 "ent-biology": dict(deck=0.25, langs=[1, 2], plan=BIOE, apart=True, fresh=True, parts=[("Биология", 100, 40, w(BIOE))], ent=True, ctx={"y_enzyme": "1.2", "y_divide": "1.3", "y_twig": "2.1", "y_heart": "2.3", "y_cross": "3.1", "y_strand": "3.2", "y_steppe": "4.1", "y_saiga": "4.3"}),
 "ent-geography": dict(deck=0.25, langs=[1, 2], plan=GEOE, apart=True, fresh=True, parts=[("География", 100, 40, w(GEOE))], ent=True, ctx={"y_gtrip": "1.2", "y_gquake": "2.1", "y_gclim": "2.2", "y_griver": "2.3", "y_gmount": "2.5", "y_gpop": "3.1", "y_gecon": "4.3", "y_gbalk": "5.1", "y_gkz": "5.2", "y_gwater": "4.5"}),
 "ent-informatics": dict(deck=0.15, langs=[1, 2], plan=INFE, apart=True, fresh=True, parts=[("Информатика", 100, 40, w(INFE, u3=1.4))], ent=True, ctx={"y_sheet": "6.1", "y_query": "5.2", "y_office": "1.2", "y_trace": "3.2", "y_album": "2.1", "y_bases": "2.2", "y_site": "6.2", "y_safe": "1.3", "y_start": "5.3", "y_func": "3.4"}),
 "ap-calculus-ab": dict(langs=[0], plan=CALC, old="ap_calc", parts=[("Section I, Part A (no calculator)", 62, 29, w(CALC)), ("Section I, Part B (calculator allowed)", 38, 13, w(CALC)), ("Section II, free response", 90, 6, None)], frq=FRQ),
 "ap-precalculus": dict(langs=[0], plan=PREC, apart=True, parts=[("Section I, Part A (no calculator)", 65, 29, share(PREC, 35, 32, 33, 0)), ("Section I, Part B (calculator allowed)", 40, 13, share(PREC, 35, 32, 33, 0)), ("Section II, free response", 70, 4, None)], frq=FRQP),
 "tmua": dict(langs=[0], plan=TMUA, apart=True, fresh=True, up=True, n=5, uk=True, parts=[("Paper 1: Applications of Mathematical Knowledge (no calculator)", 75, 20, {t: 4 for t in TMUA if t[0] == "1"}), ("Paper 2: Mathematical Reasoning (no calculator)", 75, 20, {**{t: 7 / 5 for t in TMUA if t[0] == "1"}, "2.1": 3, "2.2": 4, "2.3": 3, "2.4": 3})]),
 "esat": dict(langs=[0], plan=ESAT, apart=True, fresh=True, up=True, n=5, uk=True, opt=[1, 2, 2], parts=[(f"{x} (no calculator)", 40, 27, {k: 1 for k in ESAT if k[0] == str(i)}) for i, x in enumerate(["Mathematics 1", "Mathematics 2", "Physics", "Chemistry", "Biology"], 1)]),
 "ap-statistics": dict(langs=[0], plan=STAT, apart=True, parts=[("Section I, multiple choice (calculator allowed)", 90, 42, share(STAT, 25, 20, 20, 17.5, 17.5)), ("Section II, free response (calculator allowed)", 90, 4, None)], frq=FRQS),
 "ap-calculus-bc": dict(langs=[0], plan=CALB, apart=True, parts=[("Section I, Part A (no calculator)", 62, 29, share(CALB, 5.5, 5.5, 5.5, 7.5, 9.5, 18.5, 7.5, 7.5, 11.5, 17.5)), ("Section I, Part B (calculator allowed)", 38, 13, share(CALB, 5.5, 5.5, 5.5, 7.5, 9.5, 18.5, 7.5, 7.5, 11.5, 17.5)), ("Section II, free response", 90, 6, None)], frq=FRQB),
}
# Share of easy, medium and hard questions in an easy, medium and hard mock.
MIX = {1: (.6, .3, .1), 2: (.3, .45, .25), 3: (.1, .35, .55)}
LEVELS = [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]
COURSES["ent-math"]["ctx"] = {"x_hall": "3.4", "x_ball": "3.1", "x_shop": "1.2", "x_yurt": "4.4", "x_box": "5.2", "x_taxi": "3.1"}
READ = {t: [n for k in v.split() for n in reading.KINDS.get(k, [k])] for t, v in {
 "1.1": "r_find r_true r_false", "1.2": "r_idea r_title r_detail r_aim p_claim", "1.3": "r_infer r_cannot r_proverb", "1.4": "r_word r_style r_idiom r_mean r_device r_which", "1.5": "p_about p_only p_agree p_differ p_answer p_against"}.items()}
COURSES["ent-reading"] = dict(langs=[1, 2], plan=READ, apart=True, parts=[("Грамотность чтения", 20, 10, reading.mock_part)])
COURSES["ent-history-kz"] = dict(langs=[1, 2], plan=facts.PLAN, apart=True, parts=[("История Казахстана", 20, 20, facts.mock_part)])
COURSES["topik-1"] = dict(langs=[0], plan=topik.PLAN, old="topik1", apart=True, parts=[("듣기 Listening", 40, 30, topik.mock_listening), ("읽기 Reading", 60, 40, topik.mock_reading)])
# Courses that still have only the hand-written bank.
COURSES["ielts"] = dict(langs=[0], plan=ielts.PLAN, old="ielts", apart=True, keepmock=True, per={"3.2": 150}, parts=[("Listening", 30, 40, ielts.mock_listening), ("Academic Reading", 60, 40, ielts.mock_reading), ("Writing", 60, 2, ielts_talk.mock_writing), ("Speaking", 14, 3, ielts_talk.mock_speaking)])
ACT = {**act_eng.PLAN, **act_math.PLAN, **act_eng.READ, **act_sciq.PLAN}
COURSES["act"] = dict(opt=[3, 0, 1], langs=[0], plan=ACT, apart=True, fresh=True, parts=[("English", 35, 50, act_eng.mock_english), ("Mathematics (calculator allowed)", 50, 45, {"2.1": 9, "2.2": 10, "2.3": 9, "2.4": 9, "2.5": 8}), ("Reading", 40, 36, act_eng.mock_reading), ("Science (optional)", 40, 40, act_sciq.mock_science)])
MODULES = W("algebra quad dataq geometry functions calc calc_bc series precalc stats mathlit phys phys2 phys3 phys_rot phys_c phys_ap2 phys_ap2b phys_ap2c phys_ap2d phys_em phys_em2 phys_em3 phys_ent chem chem1 chem2 chem3 chem4 chem_ent chem_ap chem_ap2 chem_ap3 chem_ap4 chem_ap5 chem_ap6 bio bio1 bio2 bio3 bio4 bio_ent geo geo2 geo3 geo4 geo5 geo6 geo7 geo_ent bio_ap bio_ap2 bio_ap3 bio_ap4 bio_ap5 econ econ_mi econ_mi2 econ_mi3 econ_mi4 econ_fr econ_ma econ_ma2 econ_fr2 env env2 env3 env4 env_fr psy psy2 psy3 psy4 psy5 psy6 psy_fr inf inf2 inf3 inf3b inf4 inf5 inf_ent csa csa2 csa3 csa4 csa_fr csp csp2 csp3 csp4 csp_fr tmua tmua_r tmua_p esat rw_words rw_gram rw_cards rw_evid act_eng act_sciq act_math")
TITLES_KK = {"Математика": "Математика", "Физика": "Физика", "Химия": "Химия", "Биология": "Биология", "География": "География", "Информатика": "Информатика", "Математическая грамотность": "Математикалық сауаттылық", "Грамотность чтения": "Оқу сауаттылығы", "История Казахстана": "Қазақстан тарихы"}
