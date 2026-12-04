"""
Module that contains the 'command dictionaries" for various
oi:DECS system types
"""

#   A system dictionary that maps 'short' commands to the
#   WAMP uri that provides the functionality

#   Whilst the exact 'short' name is flexible, there is a convention that needs to be followed.
#   This is because the type/format of the uri args and/or the returned WAMP 'record types' may
#   depend on which uri is being called and so some method of grouping the commands to allow
#   parsing is required.

#   GET - it is assumed that all request information from the system,
#   therefore all commands must start with:
#
#   get_    For a command that is requesting information, or
#
#   With one exception - a version of a *IDN? command is implemented to allow the
#   DECS driver to be implemented in a straightforward way in QCoDeS.

# Proteox_cmd_uri_v0 for DECS versions 1.4 and below
Proteox_cmd_uri_v0:  dict[str, str]
Proteox_cmd_uri_v0 = {
    "get_SAMPLE_T"      : "oi.decs.temperature_control.DRI_MIX_CL.DRI_MIX_S.temperature",
#
    "get_MC_T"          : "oi.decs.temperature_control.DRI_MIX_CL.DRI_MIX_S.temperature",
#
    "get_MC_T_SP"       : "oi.decs.temperature_control.DRI_MIX_CL.setpoint",
    "get_MC_H"          : "oi.decs.temperature_control.DRI_MIX_CL.DRI_MIX_H.power",
#
#
    "get_STILL_T"       : "oi.decs.temperature_control.DRI_STL_S.temperature",
    "get_STILL_H"       : "oi.decs.temperature_control.DRI_STL_H.power",
#
#
    "get_CP_T"          : "oi.decs.temperature_control.DRI_CLD_S.temperature",
    "get_SRB_T"         : "oi.decs.temperature_control.SRB_GGS_CL.SRB_GGS_S.temperature",
    "get_DR2_T"         : "oi.decs.temperature_control.DRI_PT2_S.temperature",
    "get_PT2_T1"        : "oi.decs.temperature_control.PTR1_PT2_S.temperature",
    "get_DR1_T"         : "oi.decs.temperature_control.DRI_PT1_S.temperature",
    "get_PT1_T1"        : "oi.decs.temperature_control.PTR1_PT1_S.temperature",
    "get_3He_F"         : "oi.decs.flow_control.3CL_FM_01.flow",
    "get_OVC_P"         : "oi.decs.proteox.OVC_PG_01.pressure",
    "get_P1_P"          : "oi.decs.proteox.3CL_PG_01.pressure",
    "get_P2_P"          : "oi.decs.proteox.3CL_PG_02.pressure",
    "get_P3_P"          : "oi.decs.proteox.3CL_PG_03.pressure",
    "get_P4_P"          : "oi.decs.proteox.3CL_PG_04.pressure",
    "get_P5_P"          : "oi.decs.proteox.3CL_PG_05.pressure",
    "get_P6_P"          : "oi.decs.proteox.3CL_PG_06.pressure",
    "get_MAG_T"         : "oi.decs.magnetic_field_control.MAG_MSP_S.temperature",
    "get_MAG_VEC"       : "oi.decs.magnetic_field_control.VRM_01.magnetic_field_vector",
    "get_MAG_STATE"     : "oi.decs.magnetic_field_control.VRM_01.state",
    "get_SWZ_STATE"     : "oi.decs.magnetic_field_control.VRM_01.SWZ.state",
#
    "get_MAG_TARGET"    : "oi.decs.magnetic_field_control.VRM_01.field_target",
#
#
#
#
    "get_MAG_X_STATE"   : "oi.decs.magnetic_field_control.VRM_01.MAG_X.state",
    "get_MAG_Y_STATE"   : "oi.decs.magnetic_field_control.VRM_01.MAG_Y.state",
    "get_MAG_Z_STATE"   : "oi.decs.magnetic_field_control.VRM_01.MAG_Z.state",
    "get_MAG_CURR_VEC"  : "oi.decs.magnetic_field_control.VRM_01.current_vector",
#
    "get_CURR_TARGET"   : "oi.decs.magnetic_field_control.VRM_01.output_current_target",
#
    "get_a_WAMP_error"  : "oi.decs.THIS_WONT_WORK", # used for testing only
#
}

# Proteox cmd uri is required for DECS verisons 1.7
Proteox_cmd_uri:  dict[str, str]
Proteox_cmd_uri = {
    "get_SAMPLE_T"      : "oi.decs.temperature_control.DRI_MIX_CL.DRI_MIX_S.temperature",
#
    "get_MC_T"          : "oi.decs.temperature_control.DRI_MIX_CL.DRI_MIX_S.temperature",
#
    "get_MC_T_SP"       : "oi.decs.temperature_control.DRI_MIX_CL.setpoint",
    "get_MC_H"          : "oi.decs.temperature_control.DRI_MIX_CL.DRI_MIX_H.power",
#
#
    "get_STILL_T"       : "oi.decs.temperature_control.DRI_STL_S.temperature",
    "get_STILL_H"       : "oi.decs.temperature_control.DRI_STL_H.power",
#
#
    "get_CP_T"          : "oi.decs.temperature_control.DRI_CLD_S.temperature",
    "get_SRB_T"         : "oi.decs.temperature_control.SRB_GGS_CL.SRB_GGS_S.temperature",
    "get_DR2_T"         : "oi.decs.temperature_control.DRI_PT2_S.temperature",
    "get_PT2_T1"        : "oi.decs.temperature_control.PTR1_PT2_S.temperature",
    "get_DR1_T"         : "oi.decs.temperature_control.DRI_PT1_S.temperature",
    "get_PT1_T1"        : "oi.decs.temperature_control.PTR1_PT1_S.temperature",
    "get_3He_F"         : "oi.decs.flow_control.3CL_FM_01.flow",
    "get_OVC_P"         : "oi.decs.proteox.OVC_PG_01.pressure",
    "get_P1_P"          : "oi.decs.proteox.3CL_PG_01.pressure",
    "get_P2_P"          : "oi.decs.proteox.3CL_PG_02.pressure",
    "get_P3_P"          : "oi.decs.proteox.3CL_PG_03.pressure",
    "get_P4_P"          : "oi.decs.proteox.3CL_PG_04.pressure",
    "get_P5_P"          : "oi.decs.proteox.3CL_PG_05.pressure",
    "get_P6_P"          : "oi.decs.proteox.3CL_PG_06.pressure",
    "get_MAG_T"         : "oi.decs.magnetic_field_control.MAG_MSP_S.temperature",
    "get_MAG_VEC"       : "oi.decs.magnetic_field_control.VRM_01.magnetic_field_vector",
    "get_MAG_STATE"     : "oi.decs.magnetic_field_control.VRM_01.state",
    "get_SWZ_STATE"     : "oi.decs.magnetic_field_control.VRM_01.SWZ.state",
#
    "get_MAG_TARGET"    : "oi.decs.magnetic_field_control.VRM_01.field_target",
#
#
#
#
    "get_MAG_X_STATE"   : "oi.decs.magnetic_field_control.VRM_01.MAG_X.state",
    "get_MAG_Y_STATE"   : "oi.decs.magnetic_field_control.VRM_01.MAG_Y.state",
    "get_MAG_Z_STATE"   : "oi.decs.magnetic_field_control.VRM_01.MAG_Z.state",
    "get_MAG_CURR_VEC"  : "oi.decs.magnetic_field_control.VRM_01.current_vector",
#
    "get_CURR_TARGET"   : "oi.decs.magnetic_field_control.VRM_01.output_current_target",
#
    "get_a_WAMP_error"  : "oi.decs.THIS_WONT_WORK", # used for testing only
#
    "get_AV_01_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_01.state",
#
    "get_AV_02_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_02.state",
#
    "get_AV_03_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_03.state",
#
    "get_AV_04_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_04.state",
#
    "get_AV_05_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_05.state",
#
    "get_AV_06_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_06.state",
#
    "get_AV_07_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_07.state",
#
    "get_AV_08_STATE"   : "oi.decs.proteox.3CL_GHS.3CL_AV_08.state",
#
    "get_TP_01_STATE"   : "oi.decs.proteox.3CL_TP.3CL_TP_01.state",
#
}

Teslatron_cmd_uri:  dict[str, str]
Teslatron_cmd_uri = {
    "get_SAMPLE_T"       : "oi.decs.temperature_control.SPR_CLL_CL.L-S501.temperature",
#
    "get_PROBE_T"        : "oi.decs.temperature_control.SPR_CLL_CL.L-S501.temperature",
#
    "get_PROBE_TARGET_T" : "oi.decs.temperature_control.SPR_CLL_CL.setpoint",
    "get_PROBE_H"        : "oi.decs.temperature_control.SPR_CLL_CL.L-H502.power",
#
#
    "get_VTI_T"          : "oi.decs.temperature_control.VTI_1KP_CL.N-S501.temperature",
#
    "get_VTI_TARGET_T"   : "oi.decs.temperature_control.VTI_1KP_CL.setpoint",
    "get_VTI_H"          : "oi.decs.temperature_control.VTI_1KP_CL.N-H502.power",
#
#
    "get_PT2_T"          : "oi.decs.temperature_control.G-S701.temperature",
    "get_PT1_T"          : "oi.decs.temperature_control.G-S801.temperature", 
    "get_PRES"           : "oi.decs.pressure_control.VTI_FCV_CL.C-PG901.pressure",
    "get_TARGET_PRES"    : "oi.decs.pressure_control.VTI_FCV_CL.pressure_setpoint",
#
    "get_NEEDLE_PERC"    : "oi.decs.pressure_control.VTI_FCV_CL.C-NV501.state",
#
    "get_MAG_T"          : "oi.decs.temperature_control.M-S701.temperature",
    "get_MAG_VEC"        : "oi.decs.magnetic_field_control.VRM_01.magnetic_field_vector",
    "get_MAG_STATE"      : "oi.decs.magnetic_field_control.VRM_01.state",
    "get_SWZ_STATE"      : "oi.decs.magnetic_field_control.VRM_01.SWZ.state",
    "get_MAG_TARGET"     : "oi.decs.magnetic_field_control.VRM_01.field_target",
#
#
#
#
#
    "get_MAG_CURR_VEC"   : "oi.decs.magnetic_field_control.VRM_01.current_vector",
#
#
#
#
#
#
    "get_AV915"          : "oi.decs.teslatron.C-AV915.state",
    "get_AV911"          : "oi.decs.teslatron.C-AV911.state",
    "get_AV908"          : "oi.decs.teslatron.C-AV908.state",
    "get_AV903"          : "oi.decs.teslatron.C-AV903.state",
#
#
#
#
#
    "get_CIRC_RATE"      : "oi.decs.teslatron.circulate_rate",
    "get_CIRC_LINK"      : "oi.decs.teslatron.circulate_linked",
    "get_CIRC_TEMP"      : "oi.decs.teslatron.circulate_sample_temperature",
    "get_CIRC_TARGET"    : "oi.decs.teslatron.circulate_target_temperature",
    "get_CIRC_HIGH_FLOW" : "oi.decs.teslatron.circulate_high_flow",
    "get_CIRC_TEMP_STAB" : "oi.decs.teslatron.temperature_stable",
    "get_STATE"          : "oi.decs.teslatron.state",
    "get_a_WAMP_error"   : "oi.decs.THIS_WONT_WORK", # used for testing only
#
}

# first release version 1.6 DECS Teslatron cmd uri
Teslatron_cmd_uri_v0:  dict[str, str]
Teslatron_cmd_uri_v0 = {
    "get_SAMPLE_T"       : "oi.decs.temperature_control.SPR_CLL_CL.L-S501.temperature",
#
    "get_PROBE_T"        : "oi.decs.temperature_control.SPR_CLL_CL.L-S501.temperature",
#
    "get_PROBE_TARGET_T" : "oi.decs.temperature_control.SPR_CLL_CL.setpoint",
    "get_PROBE_H"        : "oi.decs.temperature_control.SPR_CLL_CL.L-H502.power",
#
#
    "get_VTI_T"          : "oi.decs.temperature_control.VTI_1KP_CL.N-S501.temperature",
#
    "get_VTI_TARGET_T"   : "oi.decs.temperature_control.VTI_1KP_CL.setpoint",
    "get_VTI_H"          : "oi.decs.temperature_control.VTI_1KP_CL.N-H502.power",
#
#
    "get_PT2_T"          : "oi.decs.temperature_control.G-S701.temperature",
    "get_PT1_T"          : "oi.decs.temperature_control.G-S801.temperature", 
    "get_PRES"           : "oi.decs.pressure_control.VTI_FCV_CL.C-PG901.pressure",
    "get_TARGET_PRES"    : "oi.decs.pressure_control.VTI_FCV_CL.pressure_setpoint",
#
    "get_NEEDLE_PERC"    : "oi.decs.pressure_control.VTI_FCV_CL.C-NV501.state",
#
    "get_MAG_T"          : "oi.decs.temperature_control.M-S701.temperature",
    "get_MAG_VEC"        : "oi.decs.magnetic_field_control.VRM_01.magnetic_field_vector",
    "get_MAG_STATE"      : "oi.decs.magnetic_field_control.VRM_01.state",
    "get_SWZ_STATE"      : "oi.decs.magnetic_field_control.VRM_01.SWZ.state",
    "get_MAG_TARGET"     : "oi.decs.magnetic_field_control.VRM_01.field_target",
#
#
#
#
#
    "get_MAG_CURR_VEC"   : "oi.decs.magnetic_field_control.VRM_01.current_vector",
#
#
#
#
#
#
    "get_AV915"          : "oi.decs.teslatron.C-AV915.state",
    "get_AV911"          : "oi.decs.teslatron.C-AV911.state",
    "get_AV908"          : "oi.decs.teslatron.C-AV908.state",
    "get_AV903"          : "oi.decs.teslatron.C-AV903.state",
#
#
#
#
#
    "get_CIRC_RATE"      : "oi.decs.teslatron.circulate_rate",
    "get_CIRC_LINK"      : "oi.decs.teslatron.circulate_linked",
    "get_CIRC_TEMP"      : "oi.decs.teslatron.circulate_sample_temperature",
    "get_CIRC_TARGET"    : "oi.decs.teslatron.circulate_target_temperature",
    "get_CIRC_HIGH_FLOW" : "oi.decs.teslatron.circulate_high_flow",
    "get_CIRC_TEMP_STAB" : "oi.decs.teslatron.temperature_stable",
    "get_STATE"          : "oi.decs.teslatron.state",
    "get_a_WAMP_error"   : "oi.decs.THIS_WONT_WORK", # used for testing only
#
}

someOtherSystemType:  dict[str, str]
someOtherSystemType = {
    # Implement other/further cmd_dict(s) as required
    "short_cmd"         : "wamp.uri"
}
