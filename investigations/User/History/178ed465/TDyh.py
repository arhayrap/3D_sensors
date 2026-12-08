import matplotlib.pyplot as plt
import matplotlib
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
import os
import sys
import glob
import uproot

plot_size = 7
plot_size = 10

fields = [
    'i_evt',
    # 'channel',
    # 'time',
    # 'baseline',
    'baseline_RMS',
    'noise',
    'amp',
    # 't_peak',
    'integral',
    # 'intfull',
    # 'risetime',
    # 'decaytime',
    # 'LP2_5',
    # 'LP2_10',
    # 'LP2_15',
    # 'LP2_20',
    # 'LP2_25',
    # 'LP2_30',
    # 'LP2_35',
    # 'LP2_40',
    # 'LP2_45',
    'LP2_50',
    # 'LP2_55',
    # 'LP2_60',
    # 'LP2_65',
    # 'LP2_70',
    # 'LP2_75',
    # 'LP2_80',
    # 'LP2_85',
    # 'LP2_90',
    # 'LP2_95',
    # 'LP2_100',
    # 'LP2_10mV',
    # 'LP2_20mV',
    # 'LP2_30mV',
    # 'LP2_50mV',
    # 'LP2_70mV',
    # 'LP2_90mV',
    # 'LP2_100mV',
    # 'LP2_120mV',
    # 'LP2_140mV',
    # 'LP2_160mV',
    # 'LP2_180mV',
    # 'LP2_200mV',
    # 'linear_RE_5',
    # 'linear_RE_10',
    # 'linear_RE_15',
    # 'linear_RE_20',
    # 'linear_RE_25',
    # 'linear_RE_30',
    # 'linear_RE_35',
    # 'linear_RE_40',
    # 'linear_RE_45',
    # 'linear_RE_50',
    # 'linear_RE_55',
    # 'linear_RE_60',
    # 'linear_RE_65',
    # 'linear_RE_70',
    # 'linear_RE_75',
    # 'linear_RE_80',
    # 'linear_RE_85',
    # 'linear_RE_90',
    # 'linear_RE_95',
    # 'linear_RE_100',
    # 'linear_RE__10mV',
    # 'linear_RE__20mV',
    # 'linear_RE__30mV',
    # 'linear_RE__50mV',
    # 'linear_RE__70mV',
    # 'linear_RE__90mV',
    # 'linear_RE__100mV',
    # 'linear_RE__120mV',
    # 'linear_RE__140mV',
    # 'linear_RE__160mV',
    # 'linear_RE__180mV',
    # 'linear_RE__200mV'
]

def find_files_old(path, sensor, tag, laser_tune, nevents):
    # proc_F_AC_LGAD_40um_strip_NEv500_BV115000mV_Laser20pc_Temp16C_Zpos*_Xpos*00000.root
    # all_files = glob.glob(f"{path}proc_F_{sensor}_NEv{nevents}_BV115000mV_Laser{laser_tune}pc_Temp16C_Zpos*_Xpos*00000.root")
    # all_files = glob.glob(f"{path}proc_F_{sensor}_{tag}_NEv{nevents}_BV115000mV_Laser{laser_tune}pc_Temp16C_Zpos42.4_Xpos*_Ypos104.200000.root")
    # filename_pattern = f"{path}proc_F_{sensor}_{tag}_NEv{nevents}_BV115000mV_Laser{laser_tune}pc_Temp16C_Zpos41.5_Xpos*00000.root"
    filename_pattern = f"{path}proc_F_{sensor}_NEv{nevents}_BV115000mV_Laser{laser_tune}pc_Temp16C_Zpos41.5_Xpos*00000.root"
    print(filename_pattern)
    all_files = glob.glob(filename_pattern)
    print(all_files)
    files = []
    Z_range = []
    X_range = []
    Y_range = []
    laser_tune = []

    map_plot_y = []
    map_plot_x = []
    map_plot_z = []

    for file in all_files:
        filename = file.split(path)[1]

        if "Zpos" not in filename or "Xpos" not in filename: 
            continue
        
        # if "Ypos" not in filename:
        #     continue

        if "Ypos" in filename:
            continue

        files.append(f"{path}{filename}")
        print(filename)
        x_pos = float(filename.split("Xpos")[1].split("00000.root")[0])
        # x_pos = float(filename.split("Xpos")[1].split("_")[0])
        y_pos = 100 # float(filename.split("Ypos")[1].split("00000.root")[0])
        # y_pos = float(filename.split("Ypos")[1].split("00000.root")[0])
        z_pos = float(filename.split("Zpos")[1].split("_")[0])
        lt = float(filename.split("mV_Laser")[1].split("pc_")[0])
        
        X_range.append(float(x_pos))
        Y_range.append(float(y_pos))
        Z_range.append(float(z_pos))
        laser_tune.append(float(lt))
        map_plot_x.append(x_pos)
        map_plot_y.append(y_pos)
        map_plot_z.append(z_pos)

    X_range = np.array(X_range)
    Y_range = np.array(Y_range)
    Z_range = np.array(Z_range)
    laser_tune = np.array(laser_tune)
    plt.scatter(map_plot_x, map_plot_y)
    plt.show()
    return files, X_range, Y_range, Z_range, laser_tune

def find_files(path, sensor, tag, laser_tune, nevents):
    full_path = f"{path}proc_F_{sensor}_{tag}_NEv{nevents}_BV115000mV_Laser*pc_Temp16C_Zpos*_Xpos*_Ypos*00000.root"
    print(full_path)
    files = glob.glob(full_path)
    # files = glob.glob(f"{path}proc_F_{sensor}_{tag}_NEv{nevents}_BV115000mV_Laser*pc_Temp16C_Zpos42.2_Xpos*_Ypos104.200000.root")
    print(files)
    Z_range = []
    X_range = []
    Y_range = []
    laser_tune = []

    map_plot_y = []
    map_plot_x = []
    map_plot_z = []

    for file in files:
        filename = file.split(path)[1]

        if "Ypos" not in filename or "Zpos" not in filename or "Xpos" not in filename: 
            continue
        
        x_pos = float(filename.split("Xpos")[1].split("_")[0])
        y_pos = float(filename.split("Ypos")[1].split("00000.root")[0])
        z_pos = float(filename.split("Zpos")[1].split("_")[0])
        lt = float(filename.split("mV_Laser")[1].split("pc_")[0])
        
        X_range.append(np.round(x_pos, 3))
        Y_range.append(np.round(y_pos, 3))
        Z_range.append(np.round(z_pos, 3))
        laser_tune.append(lt)
        map_plot_x.append(x_pos)
        map_plot_y.append(y_pos)
        map_plot_z.append(z_pos)

    X_range = np.array(X_range)
    Y_range = np.array(Y_range)
    Z_range = np.array(Z_range)
    laser_tune = np.array(laser_tune)
    plt.scatter(map_plot_x, map_plot_y)
    plt.show()
    return np.array(files), X_range, Y_range, Z_range, laser_tune

def read_file(filename):
    file = uproot.open(filename)["pulse"].arrays()
    return file

def gaus(x, A, mean, sigma):
    return A * np.exp(-((x - mean)**2) / (2*(sigma)**2))

def sigmoid(x, mean, width):
    return 1.0 / (1 + np.exp(width * (x - mean)))

def fit_gaus(hist, tag, plot_fits = False):
    os.system("mkdir -p ./Fits/")
    nbins = 30
    y, x = np.histogram(hist, bins=nbins)

    # try:
    params, pcov = curve_fit(gaus, x[0:nbins], y[0:nbins], p0=(np.mean(y), np.mean(hist), np.std(hist)))
    # except:
    #     params = [[np.mean(y), np.mean(hist), np.std(hist)], [0,0,0], [0,0,0]] 
    
    if (plot_fits):
        y_fit = [gaus(i, params[0][0], params[0][1], params[0][2]) for i in x[0:nbins]]
        fig, ax = plt.subplots(1, 1, figsize = (plot_size, plot_size))
        ax.hist(hist, bins = nbins, histtype="step")
        ax.plot(x[0:nbins], y_fit, color = "red", label = f"Mean: {np.round(params[0][1],5)}, std: {np.round(params[0][2],5)}")
        if ("amp" in tag):
            ax.set_xlabel("Amplitude [mV]")
        else:
            ax.set_xlabel("Timestamps [ns]")
        ax.set_ylabel("Number of events")
        plt.legend()
        fig.savefig(f"./Fits/{tag}.png")
        plt.close(fig)
    
    # return np.mean(y), np.mean(hist), np.std(hist)
    
    err = np.diag(pcov)
    print(params)
    print(err)

    return params[0], err[0], params[1], err[1], params[2], err[2]

def timewalk_correction(DT, AMP, poly_degree, plotting = False, tag = ""):
    fit_x_axis_points = 60
    fit_params = np.polyfit(AMP, DT, poly_degree)
    x_axis, y_axis = np.histogram(AMP, DT, bins=fit_x_axis_points)
    DT_corr = DT - np.polyval(fit_params, AMP)

    if plotting:
        size = 7
        rows = 1
        cols = 3
        fit_line = np.polyval(fit_params, x_axis)

        fig, ax = plt.subplots(rows, cols, figsize = (cols*size, rows*size)) # 0: The DT, the timewalk correction curve, the corrected DT
        ax[0].hist(DT, bins = fit_x_axis_points, histtype  = "step")
        params = curve_fit(gaus, x_axis, y_axis, p0 = (np.max(y_axis), np.mean(DT), np.std(DT)))
        y_axis = [gaus(x, params[0][0], params[0][1], params[0][2]) for x in x_axis]
        ax[0].plot(x_axis+(x_axis[1]-x_axis[0])/2, y_axis, marker = "o", color = "red")
        ax[0].set_xlabel("Delta T [ns]")
        ax[0].set_ylabel("Events")
        
        ax[1].scatter(AMP, DT, color = "black")
        ax[1].plot(x_axis, fit_line, color = "red")
        ax[1].set_xlabel("Amplitude [mV]")
        ax[1].set_ylabel("Delta T [ns]")

        x_axis, y_axis = np.histogram(DT_corr, AMP, bins=fit_x_axis_points)
        params = curve_fit(gaus, x_axis, y_axis, p0 = (np.max(y_axis), np.mean(DT_corr), np.std(DT_corr)))
        y_axis = [gaus(x, params[0][0], params[0][1], params[0][2]) for x in x_axis]
        fit_label = f"Fit: \n Amp: {np.round(params[0][0],2)}, \n mean: {np.round(params[0][1],2)}, \n sigma:{np.round(1000*params[0][2],2)}."
        ax[2].plot(x_axis+(x_axis[1]-x_axis[0])/2, y_axis, color = "red", label = fit_label, marker = "o")
        ax[2].set_xlabel("Corrected Delta T [ns]")
        ax[2].set_ylabel("Events")
        fig.savefig(f"./output_folder/timewalk_correction_{tag}.png")

    return DT_corr

def amplitude_fraction(amp, centers):
    frac = []
    indices = []
    positions = []
    sorted = np.sort(amp, axis = 1)
    sorted_index = np.argsort(amp)[:, -2::]
    indices = sorted_index[:, -2::]
    leading = sorted[:, -2::]
    frac = np.max(leading, axis = 1) / np.sum(leading, axis = 1)
    leading_centers = [] 
    for i in indices:
        leading_centers.append(centers[i])
    print(leading_centers)
    print(leading)
    leading_centers = np.array(leading_centers)
    p = (np.sum(leading_centers * leading**2, axis = 1)) / (np.sum(leading**2, axis = 1))
    positions = p
    return np.array(frac), indices, positions

# def amplitude_fraction(amp):
#     frac = []
#     indices = []
#     for i in range(len(amp)):
#         sorted = np.sort(amp[i])
#         sorted_index = np.argsort(amp[i])[-2::]
#         indices.append(sorted_index[-2::])
#         leading = sorted[-2::]
#         frac.append(np.max(leading)/np.sum(leading))
#     return np.array(frac), indices

def rec_x_position(frac, indices, algtm = "lina"): # loga
    if algtm == "lina":
        # for i in range(len(indices)):
        if indices[0] > indices[1]: # the leading strip is on the left
            return 20 + frac * 60
        if indices[0] < indices[1]: # the leading strip is on the right
            return 60 - (frac * 60)

def pos_frac_fit(pos, frac):
    plt.plot(pos, frac)
    plt.grid()
    plt.show()

def expected_resolution(amp, noise, dhdf, pitch = 100):
    leading_strips = np.sort(amp, axis=1)[:, -2::]
    leading = np.max(leading_strips, axis = 1)
    subleading = np.min(leading_strips, axis = 1)
    print("----------> ", pitch, np.std(noise[np.argsort(amp)]), dhdf, np.sqrt(leading**2 + subleading**2), (leading + subleading)**2)
    expected_res = pitch * np.std(noise[np.argsort(amp)]) * dhdf * (np.sqrt(leading**2 + subleading**2) / (leading + subleading)**2)
    return expected_res

def draw_grid(ax, center, width, pitch = 100, height = 60):
    x0 = (center - width/2000)
    rect = matplotlib.patches.Rectangle((x0, 0), width = width/1000, height = height, color = "gray", alpha = 0.3)
    ax.add_patch(rect)
    return ax

def reco_x_pos(fraction, center, inter_strip_dist = 40, rel = "lin"):
    if rel == "lin":
        reco_x = fraction*inter_strip_dist + center
        return reco_x

def get_impact_parameters(X_positions, centers):
    impact_parameters = []
    for c_i, c in enumerate(centers):
        for x in X_positions:
            if (c_i == 0):
                if (x <= centers[c_i]):
                    impact_parameters.append(c - x)
            else:
                if (x <= centers[c_i]) and (x > centers[c_i-1]):
                    impact_parameters.append(c - x)
    print(len(X_positions), len(impact_parameters))
    return impact_parameters
