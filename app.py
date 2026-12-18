import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Page Configuration & Theme
# ---------------------------------------------------------
st.set_page_config(page_title="CYBER_HACK // CSP Solver", layout="centered")

st.markdown("""
    <style>
    h2 {
        text-decoration: underline;
        text-underline-offset: 8px;
    }
    [data-testid="stCaptionContainer"] {
        font-size: 1.25rem !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚡NETWORK INFILTRATION SYSTEM⚡")
st.caption("Welcome, Netrunner! Your mission is to infiltrate the megacorp's network by assigning payloads to each node while respecting their constraints. " \
            "Each node has specific payloads it can accept, and adjacent nodes cannot have the same payload to avoid detection. " \
            "Use your skills to navigate the grid and successfully subvert the system.")

# ---------------------------------------------------------
# 2. Multi-Level Configurations
# ---------------------------------------------------------
LEVELS = {
    1: {
        "title": "Level 1: Local Subnet",
        "nodes": {
            "A": {"type": "Router", "allowed": ["Red", "Blue", "Yellow"]},
            "B": {"type": "Sentry", "allowed": ["Red", "Blue"]},
            "C": {"type": "Server", "allowed": ["Blue", "Yellow"]},
            "D": {"type": "Vault", "allowed": ["Red"]}
        },
        "edges": [("A", "B"), ("B", "C"), ("C", "D"), ("A", "C"), ("B", "D")],
        "positions": {"A": (0, 1), "B": (0, 0), "C": (1, 1), "D": (1, 0)}
    },
    2: {
        "title": "Level 2: Corporate Firewall",
        "nodes": {
            "A": {"type": "Router", "allowed": ["Red", "Blue", "Green"]},
            "B": {"type": "Sentry", "allowed": ["Green", "Blue"]},
            "C": {"type": "Sentry", "allowed": ["Blue", "Red"]},
            "D": {"type": "Database", "allowed": ["Green", "Blue"]},
            "E": {"type": "Core Vault", "allowed": ["Green"]}
        },
        "edges": [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "E"), ("C", "D"), ("D", "E")],
        "positions": {"A": (2, 2.5), "B": (0, 1.5), "C": (0, 0), "D": (2.5, 0.5), "E": (3, 1.5)}
    },
    3: {
        "title": "Level 3: Central Megacorp AI",
        "nodes": {
            "A": {"type": "Gateway", "allowed": ["Red", "Blue", "Yellow", "Purple"]},
            "B": {"type": "ICE-1", "allowed": ["Red", "Blue", "Purple"]},
            "C": {"type": "ICE-2", "allowed": ["Blue", "Yellow"]},
            "D": {"type": "Firewall", "allowed": ["Yellow", "Purple"]},
            "E": {"type": "Proxy", "allowed": ["Red", "Blue"]},
            "F": {"type": "Sub-Core", "allowed": ["Yellow", "Purple"]},
            "G": {"type": "Main AI Vault", "allowed": ["Purple"]}
        },
        "edges": [
            ("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"),
            ("D", "E"), ("B", "F"), ("E", "F"), ("D", "G"),
            ("F", "G"), ("C", "D")
        ],
        "positions": {
            "A": (0, 1), "B": (1, 1.8), "C": (1, 0.2), "D": (2.5, 1.8),
            "E": (2, 0.5), "F": (3, 1), "G": (4, 1)
        }
    }
}

COLOR_MAP = {
    "Red": "#e7041f",
    "Blue": "#0048ff",
    "Yellow": "#ffe100",
    "Green": "#00ff37",
    "Purple": "#b300ff",
    "Unassigned": "#334455"
}

# ---------------------------------------------------------
# 3. Session State Initialization
# ---------------------------------------------------------
if "current_level" not in st.session_state:
    st.session_state.current_level = 1

level_data = LEVELS[st.session_state.current_level]

# Initialize widget keys for the active level if missing
for node_id in level_data["nodes"]:
    widget_key = f"select_{st.session_state.current_level}_{node_id}"
    if widget_key not in st.session_state:
        st.session_state[widget_key] = "Unassigned"

# ---------------------------------------------------------
# 4. Automated CSP Solver
# ---------------------------------------------------------
def solve_csp(current_level_data):
    nodes = list(current_level_data["nodes"].keys())
    edges = current_level_data["edges"]

    def is_valid(node, color, current_assignment):
        if color not in current_level_data["nodes"][node]["allowed"]:
            return False
        for u, v in edges:
            if u == node and v in current_assignment and current_assignment[v] == color:
                return False
            if v == node and u in current_assignment and current_assignment[u] == color:
                return False
        return True

    def backtrack(assignment):
        if len(assignment) == len(nodes):
            return assignment

        unassigned_nodes = [n for n in nodes if n not in assignment]
        node = unassigned_nodes[0]

        for color in current_level_data["nodes"][node]["allowed"]:
            if is_valid(node, color, assignment):
                assignment[node] = color
                result = backtrack(assignment)
                if result:
                    return result
                del assignment[node]

        return None

    return backtrack({})

# ---------------------------------------------------------
# 5. Pop-up Dialog
# ---------------------------------------------------------
@st.dialog("🎉 LEVEL COMPLETE!")
def show_next_level_popup():
    st.write(f"Excellent work, Netrunner! You successfully infilrated **{level_data['title']}**.")
    
    if st.session_state.current_level < len(LEVELS):
        st.write("Ready to breach the next security sector?")
        if st.button("Proceed to Next Level ➔", use_container_width=True):
            st.session_state.current_level += 1
            st.rerun()
    else:
        st.balloons()   # Celebrate the final level completion
        st.success("🏆 YOU HAVE FULLY INFILTRATED THE MEGACORP SYSTEM!")
        if st.button("Replay from Level 1 🔄", use_container_width=True):
            st.session_state.current_level = 1
            st.rerun()

# ---------------------------------------------------------
# 6. Sidebar Controls & Callbacks (BEFORE WIDGET INSTANTIATION)
# ---------------------------------------------------------
st.sidebar.title(f"🛡️ Sector {st.session_state.current_level}")
st.sidebar.subheader(level_data["title"])

# Actions placed BEFORE rendering dropdowns so keys are safe to modify
col1, col2 = st.sidebar.columns(2)

if col1.button("🤖 Auto-Solve", use_container_width=True):
    solution = solve_csp(level_data)
    if solution:
        for node_id, payload in solution.items():
            widget_key = f"select_{st.session_state.current_level}_{node_id}"
            st.session_state[widget_key] = payload
        st.toast("Solution calculated by AI Netrunner!", icon="🤖")
        st.rerun()
    else:
        st.sidebar.error("No valid solution exists!")

if col2.button("Reset Grid", use_container_width=True):
    for node_id in level_data["nodes"]:
        widget_key = f"select_{st.session_state.current_level}_{node_id}"
        st.session_state[widget_key] = "Unassigned"
    st.rerun()

st.sidebar.markdown("---")

# Render Node Dropdown Selectboxes
assignments = {}
for node_id, data in level_data["nodes"].items():
    options = ["Unassigned"] + data["allowed"]
    widget_key = f"select_{st.session_state.current_level}_{node_id}"
    
    selected_val = st.sidebar.selectbox(
        f"Node {node_id} ({data['type']})",
        options=options,
        key=widget_key
    )
    assignments[node_id] = selected_val

# ---------------------------------------------------------
# 7. CSP Validation Logic
# ---------------------------------------------------------
def validate_csp(assignments, current_level_data):
    violations = []
    
    for node, payload in assignments.items():
        if payload != "Unassigned" and payload not in current_level_data["nodes"][node]["allowed"]:
            violations.append(f"Node {node} rejects {payload} payload!")

    for u, v in current_level_data["edges"]:
        color_u = assignments.get(u)
        color_v = assignments.get(v)
        if color_u != "Unassigned" and color_v != "Unassigned" and color_u == color_v:
            violations.append(f"Signal Collision between {u} and {v} ({color_u})!")

    all_assigned = all(p != "Unassigned" for p in assignments.values())
    is_solved = all_assigned and len(violations) == 0

    return violations, is_solved, all_assigned

violations, is_solved, all_assigned = validate_csp(assignments, level_data)

# ---------------------------------------------------------
# 8. Render Graph
# ---------------------------------------------------------
G = nx.Graph()
G.add_edges_from(level_data["edges"])

node_colors = [COLOR_MAP[assignments.get(node, "Unassigned")] for node in G.nodes()]

fig, ax = plt.subplots(figsize=(6, 4))
fig.patch.set_facecolor('#0e1117')
ax.set_facecolor('#0e1117')

nx.draw_networkx_edges(G, level_data["positions"], ax=ax, edge_color="#596E84", width=2.5, alpha=0.7)
nx.draw_networkx_nodes(G, level_data["positions"], ax=ax, node_color=node_colors, node_size=1400, edgecolors="#6ebbc9", linewidths=1.8)
nx.draw_networkx_labels(G, level_data["positions"], ax=ax, font_color='white', font_weight='bold', font_size=16)

plt.axis('off')
st.pyplot(fig)

# ---------------------------------------------------------
# 9. Status Output
# ---------------------------------------------------------
if violations:
    st.error("🚨 ALERT: " + " | ".join(violations))
elif is_solved:
    st.success("ACCESS GRANTED: NETWORK INFILTRATED!")
    show_next_level_popup()
elif all_assigned:
    st.info("STATUS: Network fully assigned.")
else:
    st.warning("STATUS: Stealth Intact. Assign payloads to all nodes...")
    
# ---------------------------------------------------------
