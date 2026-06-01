import matplotlib.pyplot as plt
import numpy as np

# Ensure these variables are available from previous cell executions
# N_vec
# optimization_times # Dictionary containing 'Gradient', 'PSO', 'GA' times

# Extracting data for the bar chart
gradient_times = optimization_times.get('Gradient', [])
pso_times = optimization_times.get('PSO', [])
ga_times = optimization_times.get('GA', [])

algorithm_labels = ['Gradient-based', 'PSO', 'Genetic Algorithm']
all_times = [gradient_times, pso_times, ga_times]

x = np.arange(len(N_vec))  # the label locations for groups
width = 0.2  # the width of the bars

fig, ax = plt.subplots(figsize=(10, 6))

# Plotting each set of bars
for i, times in enumerate(all_times):
    offset = width * (i - len(all_times) / 2 + 0.5)
    ax.bar(x + offset, times, width, label=algorithm_labels[i])

# Add some text for labels, title and custom x-axis tick labels, etc.
ax.set_xlabel('Number of users N')
ax.set_ylabel('Optimization Time (s)')
ax.set_title('UAV-MEC: Optimization Time (s) vs User Load N (Bar Chart)')
ax.set_xticks(x)
ax.set_xticklabels(N_vec)
ax.legend(loc='upper left')
ax.grid(True, alpha=0.4)
fig.tight_layout()
plt.show()

# Generate table for Excel
print("N,Gradient (ms),PSO (ms),GA (ms),Gradient Time (s),PSO Time (s),GA Time (s)")
for k, N in enumerate(N_vec):
    g_ms = results['Gradient'][k] * 1e3
    p_ms = results['PSO'][k] * 1e3
    a_ms = results['GA'][k] * 1e3
    g_s = optimization_times['Gradient'][k]
    p_s = optimization_times['PSO'][k]
    a_s = optimization_times['GA'][k]
    print(f"{N},{g_ms:.4f},{p_ms:.4f},{a_ms:.4f},{g_s:.4f},{p_s:.4f},{a_s:.4f}")
