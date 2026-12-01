export data_location="/Users/PITLab/3D_sensors/Processed_data/"
export x=41.88

export filename="proc_F_DJ_LGAD_50um_strip_10db_attenuation_LaserPosXScan_NEv1000_BV115000mV_Laser90.0pc_Temp16C_Zpos42.4_Xpos${x}_Ypos106.000000.root"
export output_folder="./Output_plots"

mkdir -p ${output_folder}

export n_bins=60
export rebin=2
export rms_range_high=1.0
export rms_range_low=1.5
export trigger=2
export reference=7
export amplitude_fraction=0.5


export conditions="baseline_RMS[${trigger}]<3"
echo $conditions
root -l -b -q "DataOverview.C(\"${data_location}/${filename}\", \"${output_folder}\", ${n_bins}, ${rebin}, ${rms_range_low}, ${rms_range_high}, ${trigger}, ${reference}, ${amplitude_fraction})"



# root -l -b -q "AmplitudeNoise.C(\"${data_location}/${filename}\", \"${output_folder}\", \"${conditions}\", ${n_bins}, ${rebin}, ${rms_range_low}, ${rms_range_high}, ${trigger}, ${mcp}, ${amplitude_fraction})"
# root -l -b -q "AmplitudeComparison.C(\"${data_location}/${filename}\", \"${output_folder}\", \"${conditions}\", ${n_bins}, ${rebin}, ${rms_range_low}, ${rms_range_high}, ${trigger}, ${mcp}, ${amplitude_fraction})"
# root -l -b -q "WaveformComparison.C(\"${data_location}/${filename}\", \"${output_folder}\", \"${conditions}\", ${n_bins}, ${rebin}, ${rms_range_low}, ${rms_range_high}, ${trigger}, ${mcp}, ${amplitude_fraction})"
