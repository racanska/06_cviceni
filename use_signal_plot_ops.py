import signal_plot_ops as spo

data = spo.load_signal_from_txt("ekg_signal.txt")
spo.plot_signal(data)