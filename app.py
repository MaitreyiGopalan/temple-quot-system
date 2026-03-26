from flask import Flask, request, render_template_string
import random

app = Flask(__name__)

# ---------- STYLE ----------
style = """
<style>
body {margin:0;font-family:Segoe UI;display:flex;}
.sidebar {width:220px;height:100vh;background:#1f3c88;color:white;padding:20px;position:fixed;}
.sidebar a {display:block;color:white;padding:10px;margin:10px 0;text-decoration:none;}
.sidebar a:hover {background:#163172;}
.main {margin-left:240px;padding:30px;width:100%;background:#f4f7fc;}
.card {background:white;padding:25px;border-radius:10px;max-width:600px;box-shadow:0 4px 10px rgba(0,0,0,0.1);}
.input-group {display:flex;align-items:center;}
.input-group input {width:60%;padding:10px;text-align:center;}
.input-group button {width:40px;height:40px;}
button {background:#1f3c88;color:white;border:none;padding:10px;border-radius:6px;}
h1 {color:#1f3c88;}
</style>
"""

sidebar = """
<div class="sidebar">
<h2>TEMPEL</h2>
<a href="/dashboard">Dashboard</a>
<a href="/quotation">Quotation</a>
<a href="/filter">Filter</a>
<a href="/about">About</a>
</div>
"""

# ---------- LOGIN ----------
@app.route("/")
def home():
    return """
    <div style='display:flex;justify-content:center;align-items:center;height:100vh;background:#eef3ff'>
    <div style='background:white;padding:30px'>
    <h1>TEMPEL</h1>
    <form action='/dashboard' method='post'>
    <input name='username' placeholder='Username'><br><br>
    <input type='password' name='password' placeholder='Password'><br><br>
    <button>Login</button>
    </form></div></div>
    """

# ---------- DASHBOARD ----------
@app.route("/dashboard", methods=["GET","POST"])
def dash():
    return style + sidebar + """
    <div class="main">
    <h1>Dashboard</h1>
    <p>Smart Quotation System</p>
    </div>
    """

# ---------- ABOUT ----------
@app.route("/about")
def about():
    return style + sidebar + """
    <div class="main">
    <h1>About TEMPEL</h1>
    <div class="card">
    <p>This system automates stator lamination quotation.</p>
    <p>Includes machine selection, cost estimation & planning.</p>
    </div>
    </div>
    """

# ---------- QUOTATION INPUT ----------
@app.route("/quotation")
def quotation():
    return style + sidebar + """
    <div class="main">
    <h1>Create Quotation</h1>

    <div class="card">
    <form action="/result" method="post" enctype="multipart/form-data">

    <label>Upload Lamination Diagram</label><br>
    <input type="file" name="file"><br><br>

    <label>Diameter</label>
    <div class="input-group">
    <button type="button" onclick="dec('d')">-</button>
    <input id="d" name="diameter" value="0">
    <button type="button" onclick="inc('d')">+</button>
    </div>

    <label>Thickness</label>
    <div class="input-group">
    <button type="button" onclick="dec('t')">-</button>
    <input id="t" name="thickness" value="0">
    <button type="button" onclick="inc('t')">+</button>
    </div>

    <button>Generate Quotation</button>
    </form>
    </div>
    </div>

<script>
function inc(id){let x=document.getElementById(id);x.value=parseInt(x.value||0)+1;}
function dec(id){let x=document.getElementById(id);if(x.value>0)x.value=parseInt(x.value)-1;}
</script>
"""

# ---------- CORE LOGIC ----------
@app.route("/result", methods=["POST"])
def result():
    d = int(request.form["diameter"])
    t = int(request.form["thickness"])

    # -------- AUTO EXTRACTION (SIMULATED) --------
    extracted_diameter = d if d > 0 else random.randint(80,150)
    extracted_thickness = t if t > 0 else random.randint(5,20)

    # -------- MACHINE LOGIC --------
    if extracted_diameter <= 100:
        machine = "Power Press 100T"
        machine_cost = 500
        tool = "Tool X"
        tool_cost = 200
        lead_time = "2 Days"
    else:
        machine = "Power Press 200T"
        machine_cost = 800
        tool = "Tool Y"
        tool_cost = 300
        lead_time = "3 Days"

    # -------- COST BREAKDOWN --------
    raw_material_cost = extracted_diameter * 2
    manufacturing_cost = extracted_thickness * 5
    delivery_time = "5 Days"

    total = machine_cost + tool_cost + raw_material_cost + manufacturing_cost

    return style + sidebar + f"""
    <div class="main">
    <h1>Quotation Report</h1>

    <div class="card">

    <h3>📌 Extracted Details</h3>
    <p>Diameter: {extracted_diameter}</p>
    <p>Thickness: {extracted_thickness}</p>

    <hr>

    <h3>⚙️ Machine Details</h3>
    <p>Machine Name: {machine}</p>
    <p>Machine Cost: {machine_cost}</p>

    <h3>🛠️ Tool Details</h3>
    <p>Tool Name: {tool}</p>
    <p>Tool Cost: {tool_cost}</p>

    <h3>💰 Cost Breakdown</h3>
    <p>Raw Material Cost: {raw_material_cost}</p>
    <p>Manufacturing Cost: {manufacturing_cost}</p>

    <h3>⏱️ Time</h3>
    <p>Lead Time: {lead_time}</p>
    <p>Delivery Time: {delivery_time}</p>

    <hr>
    <h2>Total Cost: {total}</h2>

    </div>
    </div>
    """

# ---------- FILTER ----------
@app.route("/filter")
def filter():
    return style + sidebar + """
    <div class="main">
    <h1>Filter Machines</h1>

    <div class="card">
    <form action="/filter_result" method="post">
    <input name="min" placeholder="Min Diameter"><br><br>
    <input name="max" placeholder="Max Diameter"><br><br>
    <button>Search</button>
    </form>
    </div>
    </div>
    """

@app.route("/filter_result", methods=["POST"])
def filter_result():
    min_d = int(request.form["min"])
    max_d = int(request.form["max"])

    machines = []
    if min_d <= 100:
        machines.append("Power Press 100T")
    if max_d >= 101:
        machines.append("Power Press 200T")

    items = "".join([f"<p>{m}</p>" for m in machines])

    return style + sidebar + f"""
    <div class="main">
    <h1>Available Machines</h1>
    <div class="card">{items}</div>
    </div>
    """

# ---------- RUN ----------
if __name__ == "__main__":
    app.run()