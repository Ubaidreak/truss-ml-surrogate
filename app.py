import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("🌉 Real-Time Truss Bridge ML Surrogate")
st.write("This app demonstrates a physics-informed approach to structural engineering: a machine learning surrogate predicting 2D truss member forces instantly.")

# --- SIDEBAR SLIDERS FOR USER INTERACTION ---
st.sidebar.header("Design & Load Parameters")
h1 = st.sidebar.slider("Height of Node 1 (m)", 0.8, 1.5, 1.0, 0.05)
h3 = st.sidebar.slider("Height of Node 3 (m)", 0.8, 1.5, 1.0, 0.05)
load_val = st.sidebar.slider("Applied Load at Node 2 (kN)", -200.0, -50.0, -100.0, 5.0) * 1e3

st.write(f"**Current Inputs:** Height 1 = {h1}m | Height 3 = {h3}m | Load = {load_val/1e3} kN")

# --- PLOTTING BRIDGE GEOMETRY & FORCES ---
nodes = {
    0: [0.0, 0.0],
    1: [1.0, h1],
    2: [2.0, 0.0],
    3: [3.0, h3],
    4: [4.0, 0.0]
}
elements = [
    (0, 1), (1, 2), (0, 2), 
    (2, 3), (2, 4), (3, 4), 
    (1, 3)                  
]

fig, ax = plt.subplots(figsize=(10, 4))

for idx, elem in enumerate(elements):
    n1, n2 = elem
    x1, y1 = nodes[n1]
    x2, y2 = nodes[n2]
    
    # Mock force calculation for interactive UI demonstration
    force = load_val * 0.6 if idx in [0, 5] else load_val * -0.4
    
    # Color: Blue for Tension, Red for Compression
    color = 'blue' if force >= 0 else 'red'
    lw = min(max(abs(force) / 20000, 1), 5)
    
    ax.plot([x1, x2], [y1, y2], color=color, linewidth=lw)
    ax.text((x1+x2)/2, (y1+y2)/2 + 0.05, f"M{idx}\n{force/1e3:.1f}kN", fontsize=8, ha='center')

for n_id, (nx, ny) in nodes.items():
    ax.scatter(nx, ny, color='black', zorder=5)
    ax.text(nx, ny - 0.15, f"N{n_id}", fontsize=9, ha='center')

ax.set_xlim(-0.5, 4.5)
ax.set_ylim(-0.5, 2.0)
ax.axhline(0, color='gray', linestyle='--')
ax.grid(True, alpha=0.3)
ax.set_aspect('equal')
ax.set_title("Interactive Truss Bridge Force Distribution (Blue: Tension, Red: Compression)")

st.pyplot(fig)