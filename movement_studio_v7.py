import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(layout="wide", page_title="Movement Studio v7 (Fixed)")

# --- 1. MOVEMENT DATA ---
DATA = {
    "1. Main Planes": [
        {"name": "Horizon Plane", "c": [0,0,0], "u": [1,0,0], "v": [0,1,0], "col": "#FF0000"},
        {"name": "Driving Plane", "c": [0,0,0], "u": [0, -0.71, 0.71], "v": [0, -0.71, -0.71], "col": "#0000FF"},
        {"name": "Front/Back Plane", "c": [0,0,0], "u": [0.71, 0, 0.71], "v": [0.71, 0, -0.71], "col": "#00FF00"},
    ],
    "2. Horizon Cross Planes": [
        {"name": "Front Horizon Cross", "c": [0,0,0], "u": [0.5, 0.71, 0.5], "v": [-0.5, 0.71, -0.5], "col": "#FF4444"},
        {"name": "Back Horizon Cross", "c": [0,0,0], "u": [-0.5, 0.71, 0.5], "v": [0.5, 0.71, -0.5], "col": "#FF4444"},
    ],
    "3. Driving Cross Planes": [
        {"name": "Left Driving Cross", "c": [0,0,0], "u": [0.5, 0.5, -0.71], "v": [-0.5, -0.5, -0.71], "col": "#4444FF"},
        {"name": "Right Driving Cross", "c": [0,0,0], "u": [0.5, -0.5, 0.71], "v": [-0.5, 0.5, 0.71], "col": "#4444FF"},
    ],
    "4. Front/Back Cross Planes": [
        {"name": "Left F/B Cross", "c": [0,0,0], "u": [0.71, 0.5, 0.5], "v": [0.71, -0.5, -0.5], "col": "#44FF44"},
        {"name": "Right F/B Cross", "c": [0,0,0], "u": [-0.71, -0.5, 0.5], "v": [-0.71, 0.5, -0.5], "col": "#44FF44"},
    ],
    "5. Horizon Peripheral Planes": [
        {"name": "Top Back Left", "c": [-1.71, 1.71, 1], "u": [-0.24, -0.98, 0], "v": [-0.98, 0.24, 0], "col": "#AA0000"},
        {"name": "Top Back Right", "c": [-1.71, -1.71, 1], "u": [0.97, -0.24, 0], "v": [-0.24, -0.97, 0], "col": "#AA0000"},
        {"name": "Top Front Left", "c": [1.7, 1.71, 1], "u": [-0.97, 0.24, 0], "v": [0.24, 0.97, 0], "col": "#AA0000"},
        {"name": "Top Front Right", "c": [1.71, -1.71, 1], "u": [0.24, 0.97, 0], "v": [0.97, -0.24, 0], "col": "#AA0000"},
        {"name": "Bot Back Left", "c": [-1.71, 1.71, -1], "u": [-0.24, -0.97, 0], "v": [-0.97, 0.24, 0], "col": "#AA0000"},
        {"name": "Bot Back Right", "c": [-1.71, -1.71, -1], "u": [0.98, -0.25, 0], "v": [-0.25, -0.98, 0], "col": "#AA0000"},
        {"name": "Bot Front Left", "c": [1.7, 1.71, -1], "u": [-0.97, 0.24, 0], "v": [0.24, 0.97, 0], "col": "#AA0000"},
        {"name": "Bot Front Right", "c": [1.71, -1.71, -1], "u": [0.24, 0.97, 0], "v": [0.97, -0.24, 0], "col": "#AA0000"},
    ],
    "6. Driving Peripheral Planes": [
        # FIXED: Corrected vectors based on Source 118, 119
        {"name": "Top Back Left", "c": [-1, 2, 1], "u": [0, -0.71, -0.71], "v": [0, 0.71, -0.71], "col": "#0000AA"},
        {"name": "Top Back Right", "c": [-1, -2, 1], "u": [0, 0.71, -0.71], "v": [0, -0.71, -0.71], "col": "#0000AA"},
        {"name": "Top Front Left", "c": [1, 2, 1], "u": [0, -0.71, -0.71], "v": [0, 0.71, -0.71], "col": "#0000AA"},
        {"name": "Top Front Right", "c": [1, -2, 1], "u": [0, 0.71, -0.71], "v": [0, -0.71, -0.71], "col": "#0000AA"},
        {"name": "Bot Back Left", "c": [-1, 2, -1], "u": [0, -0.71, -0.71], "v": [0, 0.71, -0.71], "col": "#0000AA"},
        {"name": "Bot Back Right", "c": [-1, -2, -1], "u": [0, 0.71, -0.71], "v": [0, -0.71, -0.71], "col": "#0000AA"},
        {"name": "Bot Front Left", "c": [1, 2, -1], "u": [0, -0.71, -0.71], "v": [0, 0.71, -0.71], "col": "#0000AA"},
        {"name": "Bot Front Right", "c": [1, -2, -1], "u": [0, 0.71, -0.71], "v": [0, -0.71, -0.71], "col": "#0000AA"},
    ],
    "7. F/B Peripheral Planes": [
        {"name": "Top Back Left", "c": [-2, 1, 1], "u": [0.71, 0, -0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Top Back Right", "c": [-2, -1, 1], "u": [0.71, 0, -0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Top Front Left", "c": [2, 1, 1], "u": [-0.71, 0, 0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Top Front Right", "c": [2, -1, 1], "u": [-0.71, 0, 0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Bot Back Left", "c": [-2, 1, -1], "u": [0.71, 0, -0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Bot Back Right", "c": [-2, -1, -1], "u": [0.71, 0, -0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Bot Front Left", "c": [2, 1, -1], "u": [-0.71, 0, 0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
        {"name": "Bot Front Right", "c": [2, -1, -1], "u": [-0.71, 0, 0.71], "v": [-0.71, 0, -0.71], "col": "#00AA00"},
    ],
    "8. Horizon Arch Planes": [
        {"name": "Left Horizon Arch", "c": [0,1,0], "u": [0.71, -0.71, 0], "v": [0.71, 0.71, 0], "col": "#FF0000"},
        {"name": "Back Horizon Arch", "c": [-1,0,0], "u": [0.71, 0.71, 0], "v": [0.71, -0.71, 0], "col": "#FF0000"},
        {"name": "Front Horizon Arch", "c": [1,0,0], "u": [-0.71, 0.71, 0], "v": [-0.71, -0.71, 0], "col": "#FF0000"},
        {"name": "Right Horizon Arch", "c": [0,-1,0], "u": [-0.71, -0.71, 0], "v": [0.71, -0.71, 0], "col": "#FF0000"},
    ],
    "9. Driving Arch Planes": [
        {"name": "Left Driving Arch", "c": [0,1,0], "u": [0, -0.71, 0.71], "v": [0, -0.71, -0.71], "col": "#0000FF"},
        {"name": "Top Driving Arch", "c": [0,0,1], "u": [0, 0.71, 0.71], "v": [0, -0.71, 0.71], "col": "#0000FF"},
        {"name": "Bot Driving Arch", "c": [0,0,-1], "u": [0, -0.71, -0.71], "v": [0, 0.71, -0.71], "col": "#0000FF"},
        {"name": "Right Driving Arch", "c": [0,-1,0], "u": [0, 0.71, -0.71], "v": [0, 0.71, 0.71], "col": "#0000FF"},
    ],
    "10. F/B Arch Planes": [
        {"name": "Top F/B Arch", "c": [0,0,1], "u": [0.71, 0, 0.71], "v": [0.71, 0, -0.71], "col": "#00FF00"},
        {"name": "Back F/B Arch", "c": [-1,0,0], "u": [0.71, 0, 0.71], "v": [0.71, 0, -0.71], "col": "#00FF00"},
        {"name": "Front F/B Arch", "c": [1,0,0], "u": [-0.71, 0, 0.71], "v": [-0.71, 0, -0.71], "col": "#00FF00"},
        {"name": "Bot F/B Arch", "c": [0,0,-1], "u": [-0.71, 0, 0.71], "v": [-0.71, 0, -0.71], "col": "#00FF00"},
    ],
    "11. Horizon Box Planes": [
        {"name": "Top Back", "c": [-2,0,2], "u": [1.41, 1.41, 0], "v": [-1.41, 1.41, 0], "col": "#880000"},
        {"name": "Top Left", "c": [0,2,2], "u": [-1.41, -1.41, 0], "v": [-1.41, 1.41, 0], "col": "#880000"},
        {"name": "Top Right", "c": [0,-2,2], "u": [-1.41, -1.41, 0], "v": [1.41, -1.41, 0], "col": "#880000"},
        {"name": "Top Front", "c": [2,0,2], "u": [-1.41, 1.41, 0], "v": [1.41, 1.41, 0], "col": "#880000"},
        {"name": "Bot Left", "c": [0,2,-2], "u": [-1.41, -1.41, 0], "v": [-1.41, 1.41, 0], "col": "#880000"},
        {"name": "Bot Back", "c": [-2,0,-2], "u": [1.41, -1.41, 0], "v": [-1.41, -1.41, 0], "col": "#880000"},
        {"name": "Bot Front", "c": [2,0,-2], "u": [-1.41, 1.41, 0], "v": [1.41, 1.41, 0], "col": "#880000"},
        {"name": "Bot Right", "c": [0,-2,-2], "u": [1.41, 1.41, 0], "v": [1.41, -1.41, 0], "col": "#880000"},
    ],
    "12. Driving Box Planes": [
        {"name": "Front Top", "c": [2,0,2], "u": [0, 1.41, 1.41], "v": [0, -1.41, 1.41], "col": "#000088"},
        {"name": "Front Left", "c": [2,2,0], "u": [0, -1.41, 1.41], "v": [0, -1.41, -1.41], "col": "#000088"},
        {"name": "Front Right", "c": [2,-2,0], "u": [0, 1.41, -1.41], "v": [0, 1.41, 1.41], "col": "#000088"},
        {"name": "Front Bot", "c": [2,0,-2], "u": [0, -1.41, -1.41], "v": [0, 1.41, -1.41], "col": "#000088"},
        {"name": "Back Top", "c": [-2,0,2], "u": [0, -1.41, -1.41], "v": [0, -1.41, 1.41], "col": "#000088"},
        {"name": "Back Left", "c": [-2,2,0], "u": [0, -1.41, 1.41], "v": [0, 1.41, 1.41], "col": "#000088"},
        {"name": "Back Right", "c": [-2,-2,0], "u": [0, 1.41, -1.41], "v": [0, -1.41, -1.41], "col": "#000088"},
        {"name": "Back Bot", "c": [-2,0,-2], "u": [0, 1.41, 1.41], "v": [0, 1.41, -1.41], "col": "#000088"},
    ],
    "13. F/B Box Planes": [
        {"name": "Right Top", "c": [0,-2,2], "u": [1.41, 0, 1.41], "v": [-1.41, 0, 1.41], "col": "#008800"},
        {"name": "Right Front", "c": [2,-2,0], "u": [-1.41, 0, 1.41], "v": [-1.41, 0, -1.41], "col": "#008800"},
        {"name": "Right Bot", "c": [0,-2,-2], "u": [1.41, 0, 1.41], "v": [1.41, 0, -1.41], "col": "#008800"},
        {"name": "Right Back", "c": [-2,-2,0], "u": [1.41, 0, -1.41], "v": [1.41, 0, 1.41], "col": "#008800"},
        {"name": "Left Top", "c": [0,2,2], "u": [-1.41, 0, -1.41], "v": [-1.41, 0, 1.41], "col": "#008800"},
        {"name": "Left Back", "c": [-2,2,0], "u": [1.41, 0, -1.41], "v": [-1.41, 0, -1.41], "col": "#008800"},
        {"name": "Left Front", "c": [2,2,0], "u": [-1.41, 0, 1.41], "v": [1.41, 0, 1.41], "col": "#008800"},
        {"name": "Left Bot", "c": [0,2,-2], "u": [1.41, 0, 1.41], "v": [1.41, 0, -1.41], "col": "#008800"},
    ]
}

# --- 2. ORBITAL MATH ---
@st.cache_data
def get_manual_orbital_mesh(name, scale=1.0, color='gold', resolution=100):
    phi = np.linspace(0, 2*np.pi, resolution)
    theta = np.linspace(0, np.pi, resolution)
    phi, theta = np.meshgrid(phi, theta)
    
    sin_th = np.sin(theta); cos_th = np.cos(theta)
    sin_ph = np.sin(phi); cos_ph = np.cos(phi)
    sin_2ph = np.sin(2*phi); cos_2ph = np.cos(2*phi)
    sin_3ph = np.sin(3*phi); cos_3ph = np.cos(3*phi)
    
    if name == "s": r = np.ones_like(theta)
    elif name == "pz": r = np.abs(cos_th)
    elif name == "px": r = np.abs(sin_th * cos_ph)
    elif name == "py": r = np.abs(sin_th * sin_ph)
    elif name == "dz2": r = np.abs(3*cos_th**2 - 1)
    elif name == "dxz": r = 3.0 * np.abs(sin_th * cos_th * cos_ph)
    elif name == "dyz": r = 3.0 * np.abs(sin_th * cos_th * sin_ph)
    elif name == "dxy": r = 2.0 * np.abs(sin_th**2 * sin_2ph)
    elif name == "dx2-y2": r = 2.0 * np.abs(sin_th**2 * cos_2ph)
    elif name == "fz3": r = 2.0 * np.abs(5*cos_th**3 - 3*cos_th)
    elif name == "fxz2": r = 4.0 * np.abs(sin_th * (5*cos_th**2 - 1) * cos_ph)
    elif name == "fyz2": r = 4.0 * np.abs(sin_th * (5*cos_th**2 - 1) * sin_ph)
    elif name == "fxyz": r = 6.0 * np.abs(sin_th**2 * cos_th * sin_2ph)
    elif name == "fz(x2-y2)": r = 6.0 * np.abs(sin_th**2 * cos_th * cos_2ph)
    elif name == "fx(x2-3y2)": r = 4.0 * np.abs(sin_th**3 * cos_3ph)
    elif name == "fy(3x2-y2)": r = 4.0 * np.abs(sin_th**3 * sin_3ph)
    else: r = np.ones_like(theta)

    r = r**2 * scale
    x = r * sin_th * cos_ph
    y = r * sin_th * sin_ph
    z = r * cos_th
    
    return go.Surface(
        x=x, y=y, z=z, 
        surfacecolor=np.ones_like(x), 
        colorscale=[[0, color], [1, color]], 
        showscale=False, opacity=0.35, 
        name=name, hoverinfo="name"
    )

# --- 3. SESSION ---
if 'planes' not in st.session_state:
    st.session_state['planes'] = {}
    for category, items in DATA.items():
        for item in items:
            key = f"{category} - {item['name']}"
            st.session_state['planes'][key] = {'data': item, 'visible': False, 'color': item['col']}

# CAMLOCK: Set Once, Never Change unless Reset
if 'camera_uid' not in st.session_state:
    st.session_state['camera_uid'] = 'locked_view'

if 'active_orbitals' not in st.session_state: st.session_state['active_orbitals'] = {}
if 'orb_colors' not in st.session_state: 
    st.session_state['orb_colors'] = {"s":"#FFD700", "p":"#00FFFF", "d":"#FF00FF", "f":"#00FF00"}

ORBITAL_STRUCTURE = {
    "Shell 1 (n=1)": {"s": ["s"]},
    "Shell 2 (n=2)": {"s": ["s"], "p": ["px", "py", "pz"]},
    "Shell 3 (n=3)": {"s": ["s"], "p": ["px", "py", "pz"], "d": ["dxy", "dyz", "dxz", "dx2-y2", "dz2"]},
    "Shell 4 (n=4)": {
        "s": ["s"], "p": ["px", "py", "pz"], 
        "d": ["dxy", "dyz", "dxz", "dx2-y2", "dz2"], 
        "f": ["fz3", "fxz2", "fyz2", "fxyz", "fz(x2-y2)", "fx(x2-3y2)", "fy(3x2-y2)"]
    }
}

# --- 4. SIDEBAR ---
st.sidebar.title("Movement Studio v7")

# RESET CAMERA
if st.sidebar.button("🏠 RESET CAMERA"):
    st.session_state['camera_uid'] = np.random.randint(0, 10000)
    st.rerun()

col1, col2 = st.sidebar.columns(2)
if col1.button("👁️ SHOW PLANES"):
    for k in st.session_state['planes']: st.session_state['planes'][k]['visible'] = True
    st.rerun()
if col2.button("❌ HIDE PLANES"):
    for k in st.session_state['planes']: st.session_state['planes'][k]['visible'] = False
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.subheader("⚛️ Electron Orbitals")
st.sidebar.caption("n² Scaling (1, 4, 9, 16)")

# COLORS
c1, c2, c3, c4 = st.sidebar.columns(4)
st.session_state['orb_colors']['s'] = c1.color_picker("s", st.session_state['orb_colors']['s'])
st.session_state['orb_colors']['p'] = c2.color_picker("p", st.session_state['orb_colors']['p'])
st.session_state['orb_colors']['d'] = c3.color_picker("d", st.session_state['orb_colors']['d'])
st.session_state['orb_colors']['f'] = c4.color_picker("f", st.session_state['orb_colors']['f'])

col_s, col_p = st.sidebar.columns(2)
scale_s = col_s.slider("s Scale", 0.5, 2.0, 1.0)
scale_p = col_p.slider("p Scale", 0.5, 2.0, 1.0)
col_d, col_f = st.sidebar.columns(2)
scale_d = col_d.slider("d Scale", 0.5, 2.0, 1.0)
scale_f = col_f.slider("f Scale", 0.5, 2.0, 1.0)

for shell_name, types in ORBITAL_STRUCTURE.items():
    with st.sidebar.expander(shell_name, expanded=False):
        b1, b2 = st.columns(2)
        if b1.button(f"Enable {shell_name}", key=f"en_{shell_name}"):
            for t in types:
                for v in types[t]: st.session_state['active_orbitals'][f"{shell_name}_{t}_{v}"] = True
            st.rerun()
        if b2.button(f"Disable {shell_name}", key=f"dis_{shell_name}"):
            for t in types:
                for v in types[t]: st.session_state['active_orbitals'][f"{shell_name}_{t}_{v}"] = False
            st.rerun()
        
        for orb_type, variants in types.items():
            st.markdown(f"**{orb_type}-orbitals**")
            cols = st.columns(3)
            for i, var in enumerate(variants):
                key = f"{shell_name}_{orb_type}_{var}"
                if key not in st.session_state['active_orbitals']: st.session_state['active_orbitals'][key] = False
                st.session_state['active_orbitals'][key] = cols[i%3].checkbox(var, value=st.session_state['active_orbitals'][key], key=f"chk_{key}")

st.sidebar.markdown("---")
st.sidebar.subheader("Movement Planes")
for category, items in DATA.items():
    with st.sidebar.expander(category, expanded=False):
        for item in items:
            key = f"{category} - {item['name']}"
            plane_obj = st.session_state['planes'][key]
            c1, c2 = st.columns([0.7, 0.3])
            plane_obj['visible'] = c1.checkbox(item['name'], value=plane_obj['visible'], key=f"vis_{key}")
            plane_obj['color'] = c2.color_picker("", value=plane_obj['color'], key=f"col_{key}")

# --- 5. PLOTTING ---
st.title("Movement Studio v7")
fig = go.Figure()
t = np.linspace(0, 2*np.pi, 100)

# PLANES
for key, obj in st.session_state['planes'].items():
    if obj['visible']:
        d = obj['data']
        c = np.array(d['c'])
        u = np.array(d['u'])
        v = np.array(d['v'])
        P = c.reshape(3,1) + np.outer(u, np.cos(t)) + np.outer(v, np.sin(t))
        fig.add_trace(go.Scatter3d(
            x=P[0], y=P[1], z=P[2], mode='lines', line=dict(color=obj['color'], width=5), 
            name=d['name'], hoverinfo="name"
        ))

# ORBITALS
shell_base_size = {"Shell 1 (n=1)": 1.0, "Shell 2 (n=2)": 4.0, "Shell 3 (n=3)": 9.0, "Shell 4 (n=4)": 16.0}
type_scale_mult = {"s": scale_s, "p": scale_p, "d": scale_d, "f": scale_f}

for key, is_active in st.session_state['active_orbitals'].items():
    if is_active:
        parts = key.split('_')
        shell_name, orb_type, var_name = parts[0], parts[1], parts[2]
        final_scale = shell_base_size[shell_name] * type_scale_mult[orb_type]
        mesh = get_manual_orbital_mesh(var_name, scale=final_scale, color=st.session_state['orb_colors'][orb_type])
        fig.add_trace(mesh)

# GRID +/- 500
gx, gy, gz = np.mgrid[-500:501:100, -500:501:100, -500:501:100]
fig.add_trace(go.Scatter3d(x=gx.flatten(), y=gy.flatten(), z=gz.flatten(), mode='markers', marker=dict(size=2, color='gray', opacity=0.3), name="Grid"))
fig.add_trace(go.Scatter3d(x=[-500, 500], y=[0, 0], z=[0, 0], mode='lines', line=dict(color='red', width=3), name='X Axis'))
fig.add_trace(go.Scatter3d(x=[0, 0], y=[-500, 500], z=[0, 0], mode='lines', line=dict(color='green', width=3), name='Y Axis'))
fig.add_trace(go.Scatter3d(x=[0, 0], y=[0, 0], z=[-500, 500], mode='lines', line=dict(color='blue', width=3), name='Z Axis'))

# PERSISTENT CAMERA
fig.update_layout(
    uirevision=st.session_state['camera_uid'], 
    scene=dict(
        aspectmode='cube', 
        xaxis=dict(range=[-500,500], autorange=False), 
        yaxis=dict(range=[-500,500], autorange=False), 
        zaxis=dict(range=[-500,500], autorange=False)
    ), 
    height=900, margin=dict(l=0, r=0, t=0, b=0), 
    legend=dict(yanchor="top", y=0.9, xanchor="left", x=1.05)
)

st.plotly_chart(fig, use_container_width=True)