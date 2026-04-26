# from fastapi import FastAPI
# import sqlite3
# import pandas as pd
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()

# # CORS allow React frontend
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # development ke liye *, production mein specific origin
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# def get_data(query):
#     conn = sqlite3.connect("database/expenses.db")
#     df = pd.read_sql_query(query, conn)
#     conn.close()
#     return df

# @app.get("/total_expense")
# def total_expense():
#     df = get_data("SELECT * FROM expenses")
#     total = df['amount'].sum()
#     return {"total_expense": total}

# @app.get("/category_expense")
# def category_expense():
#     df = get_data("SELECT * FROM expenses")
#     category_sum = df.groupby('category')['amount'].sum().to_dict()
#     return category_sum










# from fastapi import FastAPI, Request, Form
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
# from fastapi.staticfiles import StaticFiles

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()

# # static files (CSS/JS)
# app.mount("/static", StaticFiles(directory="static"), name="static")

# # HTML templates
# templates = Jinja2Templates(directory="templates")


# # 🏠 Home Page
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     expenses = get_expenses()
#     total = total_expense()
#     ai = run_agents(expenses)

#     return templates.TemplateResponse("index.html", {
#         "request": request,
#         "expenses": expenses,
#         "total": total,
#         "analysis": ai["analysis"],
#         "savings": ai["savings"],
#         "budget": ai["budget"]
#     })


# # ➕ Add Expense
# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):

#     add_expense(title, category, amount, expense_date)

#     return {"message": "Expense added successfully"}

















# from fastapi import FastAPI, Request, Form
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
# from fastapi.staticfiles import StaticFiles

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()

# # static files (CSS/JS)
# app.mount("/static", StaticFiles(directory="static"), name="static")

# # HTML templates
# templates = Jinja2Templates(directory="templates")


# # 🏠 Home Page
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     expenses = get_expenses()
#     total = total_expense()

#     # 🔥 SAFE AI CALL
#     try:
#         ai = run_agents(expenses)

#         # ✅ SAFE EXTRACTION (IMPORTANT FIX)
#         analysis = ai.get("analysis", "No analysis available")
#         savings = ai.get("savings", "No savings suggestion")
#         budget = ai.get("budget", "No budget plan")

#     except Exception as e:
#         # 🔥 fallback (so app crash na ho)
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     return templates.TemplateResponse(
#         "index.html",
#         {
#             "request": request,
#             "expenses": expenses,
#             "total": total,
#             "analysis": analysis,
#             "savings": savings,
#             "budget": budget
#         }
#     )


# # ➕ Add Expense
# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return {"message": "Expense added successfully"}







# from fastapi import FastAPI, Request, Form
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
# from fastapi.staticfiles import StaticFiles

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()

# app.mount("/static", StaticFiles(directory="static"), name="static")

# templates = Jinja2Templates(directory="templates")


# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     try:
#         expenses = get_expenses()
#         total = total_expense()

#         clean_expenses = []
#         for e in expenses:
#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": str(e.get("category", "")),
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         ai = run_agents(clean_expenses)

#         analysis = "No analysis"
#         savings = "No savings"
#         budget = "No budget"

#         if isinstance(ai, dict):
#             analysis = str(ai.get("analysis", analysis))
#             savings = str(ai.get("savings", savings))
#             budget = str(ai.get("budget", budget))

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     return templates.TemplateResponse(
#         "index.html",
#         {
#             "request": request,
#             "expenses": clean_expenses,
#             "total": float(total or 0),
#             "analysis": analysis,
#             "savings": savings,
#             "budget": budget
#         }
#     )


# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return {"message": "Expense added successfully"}











# from fastapi import FastAPI, Form
# from fastapi.staticfiles import StaticFiles
# from fastapi.responses import JSONResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()

# # serve static files (HTML, CSS, JS)
# app.mount("/static", StaticFiles(directory="static"), name="static")


# # ✅ GET ALL DATA (API)
# @app.get("/api/data")
# def get_data():
#     try:
#         expenses = get_expenses()
#         total = total_expense()

#         clean_expenses = []
#         for e in expenses:
#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": str(e.get("category", "")),
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         ai = run_agents(clean_expenses)

#         analysis = ai.get("analysis", "No analysis") if isinstance(ai, dict) else "No analysis"
#         savings = ai.get("savings", "No savings") if isinstance(ai, dict) else "No savings"
#         budget = ai.get("budget", "No budget") if isinstance(ai, dict) else "No budget"

#         return {
#             "expenses": clean_expenses,
#             "total": float(total or 0),
#             "analysis": analysis,
#             "savings": savings,
#             "budget": budget
#         }

#     except Exception as e:
#         return {
#             "expenses": [],
#             "total": 0,
#             "analysis": "Error",
#             "savings": "Error",
#             "budget": str(e)
#         }


# # ✅ ADD EXPENSE
# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return RedirectResponse("/static/index.html", status_code=303)








# from fastapi import FastAPI, Form
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()


# @app.get("/", response_class=HTMLResponse)
# def home():

#     try:
#         expenses = get_expenses()
#         total = total_expense()

#         clean_expenses = []
#         for e in expenses:
#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": str(e.get("category", "")),
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         ai = run_agents(clean_expenses)

#         analysis = "No analysis"
#         savings = "No savings"
#         budget = "No budget"

#         if isinstance(ai, dict):
#             analysis = str(ai.get("analysis", analysis))
#             savings = str(ai.get("savings", savings))
#             budget = str(ai.get("budget", budget))

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     # 🔥 HTML directly return
#     expense_list = "".join([
#         f"<li>{e['title']} - {e['category']} - Rs {e['amount']}</li>"
#         for e in clean_expenses
#     ])

#     html_content = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <style>
#             body {{
#                 font-family: Arial;
#                 padding: 20px;
#                 background: #f5f5f5;
#             }}
#             h1 {{ color: #333; }}
#             .box {{
#                 background: white;
#                 padding: 15px;
#                 margin: 10px 0;
#                 border-radius: 10px;
#                 box-shadow: 0 0 10px rgba(0,0,0,0.1);
#             }}
#         </style>
#     </head>
#     <body>

#         <h1>💰 Expense Dashboard</h1>

#         <div class="box">
#             <h2>Total: Rs {total}</h2>
#         </div>

#         <div class="box">
#             <h3>Expenses</h3>
#             <ul>
#                 {expense_list}
#             </ul>
#         </div>

#         <div class="box">
#             <h2>AI Analysis</h2>
#             <p>{analysis}</p>
#         </div>

#         <div class="box">
#             <h2>Savings Tips</h2>
#             <p>{savings}</p>
#         </div>

#         <div class="box">
#             <h2>Budget Plan</h2>
#             <p>{budget}</p>
#         </div>

#         <div class="box">
#             <h2>Add Expense</h2>
#             <form action="/add" method="post">
#                 <input name="title" placeholder="Title" required><br><br>
#                 <input name="category" placeholder="Category" required><br><br>
#                 <input name="amount" type="number" placeholder="Amount" required><br><br>
#                 <input name="expense_date" type="date" required><br><br>
#                 <button type="submit">Add Expense</button>
#             </form>
#         </div>

#     </body>
#     </html>
#     """

#     return HTMLResponse(content=html_content)


# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return {"message": "Expense added successfully"}









# from fastapi import FastAPI, Form
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()


# @app.get("/", response_class=HTMLResponse)
# def home():

#     try:
#         expenses = get_expenses()
#         total = total_expense()

#         clean_expenses = []
#         for e in expenses:
#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": str(e.get("category", "")),
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         ai = run_agents(clean_expenses)

#         analysis = "No analysis"
#         savings = "No savings"
#         budget = "No budget"

#         if isinstance(ai, dict):
#             analysis = str(ai.get("analysis", analysis))
#             savings = str(ai.get("savings", savings))
#             budget = str(ai.get("budget", budget))

#         total_value = float(total or 0)

#     except Exception as e:
#         clean_expenses = []
#         total_value = 0
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     # -------------------------
#     # CATEGORY WISE DATA (FOR CHART)
#     # -------------------------
#     category_data = {}
#     for e in clean_expenses:
#         cat = e["category"]
#         category_data[cat] = category_data.get(cat, 0) + e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     # -------------------------
#     # EXPENSE LIST HTML
#     # -------------------------
#     expense_list = "".join([
#         f"""
#         <div class="item">
#             <span>{e['title']}</span>
#             <span>{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """
#         for e in clean_expenses
#     ])

#     # -------------------------
#     # FULL HTML DASHBOARD
#     # -------------------------
#     html_content = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin: 0;
#                 background: #f4f6f9;
#             }}

#             .header {{
#                 background: #1e293b;
#                 color: white;
#                 padding: 20px;
#                 text-align: center;
#             }}

#             .container {{
#                 padding: 20px;
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 20px;
#             }}

#             .card {{
#                 background: white;
#                 padding: 20px;
#                 border-radius: 12px;
#                 box-shadow: 0 0 10px rgba(0,0,0,0.1);
#             }}

#             .full {{
#                 grid-column: span 2;
#             }}

#             .item {{
#                 display: flex;
#                 justify-content: space-between;
#                 padding: 8px;
#                 border-bottom: 1px solid #ddd;
#             }}

#             .big {{
#                 font-size: 30px;
#                 font-weight: bold;
#             }}

#             input, button {{
#                 padding: 10px;
#                 margin: 5px;
#             }}

#             button {{
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#                 cursor: pointer;
#             }}

#             button:hover {{
#                 background: #1d4ed8;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total Expenses</h2>
#                 <div class="big">Rs {total_value}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>
#                 <form action="/add" method="post">
#                     <input name="title" placeholder="Title" required><br>
#                     <input name="category" placeholder="Category" required><br>
#                     <input name="amount" type="number" placeholder="Amount" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button type="submit">Add</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>📊 Category Wise Spending</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>🧾 Expenses</h2>
#                 {expense_list}
#             </div>

#             <div class="card full">
#                 <h2>🤖 AI Analysis</h2>
#                 <p>{analysis}</p>
#             </div>

#             <div class="card full">
#                 <h2>💡 Savings Tips</h2>
#                 <p>{savings}</p>
#             </div>

#             <div class="card full">
#                 <h2>📌 Budget Plan</h2>
#                 <p>{budget}</p>
#             </div>

#         </div>

#         <script>
#             const ctx = document.getElementById('chart');

#             new Chart(ctx, {{
#                 type: 'pie',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{
#                         data: {values}
#                     }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(content=html_content)


# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return HTMLResponse("""
#         <h2>Expense Added Successfully</h2>
#         <a href="/">Go Back</a>
#     """)









# from fastapi import FastAPI, Form
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()


# @app.get("/", response_class=HTMLResponse)
# def home():

#     try:
#         expenses = get_expenses()
#         total = float(total_expense() or 0)

#         clean_expenses = []
#         for e in expenses:
#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": str(e.get("category", "")),
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         ai = run_agents(clean_expenses)

#         analysis = ai.get("analysis", "No analysis")
#         savings = ai.get("savings", "No savings")
#         budget = ai.get("budget", "No budget")

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     # category wise data
#     category_data = {}
#     for e in clean_expenses:
#         cat = e["category"]
#         category_data[cat] = category_data.get(cat, 0) + e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     expense_cards = ""
#     for e in clean_expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="cat">{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin: 0;
#                 background: #eef2f7;
#             }}

#             .header {{
#                 background: #111827;
#                 color: white;
#                 padding: 15px;
#                 text-align: center;
#             }}

#             .container {{
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 15px;
#                 padding: 15px;
#             }}

#             .card {{
#                 background: white;
#                 padding: 15px;
#                 border-radius: 12px;
#                 box-shadow: 0 2px 8px rgba(0,0,0,0.1);
#             }}

#             .full {{
#                 grid-column: span 2;
#             }}

#             .big {{
#                 font-size: 28px;
#                 font-weight: bold;
#                 color: #2563eb;
#             }}

#             .expense {{
#                 display: flex;
#                 justify-content: space-between;
#                 padding: 8px;
#                 border-bottom: 1px solid #eee;
#             }}

#             .cat {{
#                 color: gray;
#             }}

#             input, button {{
#                 padding: 8px;
#                 margin: 5px;
#                 width: 90%;
#             }}

#             button {{
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#                 cursor: pointer;
#                 border-radius: 6px;
#             }}

#             button:hover {{
#                 background: #1d4ed8;
#             }}

#             canvas {{
#                 max-width: 350px;
#                 margin: auto;
#             }}

#             .ai-box {{
#                 background: #f8fafc;
#                 padding: 10px;
#                 border-left: 4px solid #2563eb;
#                 margin: 5px 0;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total Expense</h2>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>
#                 <form action="/add" method="post">
#                     <input name="title" placeholder="Title (Pizza, Uber, Shirt)" required><br>
#                     <input name="category" placeholder="Food / Travel / Shopping" required><br>
#                     <input name="amount" type="number" placeholder="Amount" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button>Add Expense</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>📊 Category Wise Spending</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>🧾 Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>🤖 AI Analysis</h2>
#                 <div class="ai-box">{analysis}</div>
#             </div>

#             <div class="card full">
#                 <h2>💡 Savings Tips</h2>
#                 <div class="ai-box">{savings}</div>
#             </div>

#             <div class="card full">
#                 <h2>📌 Budget Plan</h2>
#                 <div class="ai-box">{budget}</div>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{
#                         data: {values}
#                     }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return HTMLResponse("""
#         <h2>✅ Expense Added</h2>
#         <a href="/">Go Back Dashboard</a>
#     """)









# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# @app.get("/", response_class=HTMLResponse)
# def home():

#     try:
#         expenses = get_expenses()

#         # -------------------------
#         # CLEAN + LIMIT CATEGORIES
#         # -------------------------
#         allowed_categories = ["Food", "Travel", "Shopping"]

#         clean_expenses = []
#         for e in expenses:
#             cat = str(e.get("category", "")).title()

#             if cat not in allowed_categories:
#                 continue

#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": cat,
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         # -------------------------
#         # FIX TOTAL = 2000 (CAP)
#         # -------------------------
#         total = 2000

#         # -------------------------
#         # AI
#         # -------------------------
#         ai = run_agents(clean_expenses) if clean_expenses else {}

#         analysis = ai.get("analysis", "No analysis")
#         savings = ai.get("savings", "No savings")
#         budget = ai.get("budget", "No budget")

#     except Exception as e:
#         clean_expenses = []
#         total = 2000
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     # -------------------------
#     # CATEGORY DATA
#     # -------------------------
#     category_data = {
#         "Food": 0,
#         "Travel": 0,
#         "Shopping": 0
#     }

#     for e in clean_expenses:
#         cat = e["category"]
#         if cat in category_data:
#             category_data[cat] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     # -------------------------
#     # EXPENSE UI
#     # -------------------------
#     expense_cards = ""
#     for e in clean_expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="cat">{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     # -------------------------
#     # HTML (SAME DESIGN)
#     # -------------------------
#     html = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin: 0;
#                 background: #eef2f7;
#             }}

#             .header {{
#                 background: #111827;
#                 color: white;
#                 padding: 15px;
#                 text-align: center;
#             }}

#             .container {{
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 15px;
#                 padding: 15px;
#             }}

#             .card {{
#                 background: white;
#                 padding: 15px;
#                 border-radius: 12px;
#                 box-shadow: 0 2px 8px rgba(0,0,0,0.1);
#             }}

#             .full {{
#                 grid-column: span 2;
#             }}

#             .big {{
#                 font-size: 28px;
#                 font-weight: bold;
#                 color: #2563eb;
#             }}

#             .expense {{
#                 display: flex;
#                 justify-content: space-between;
#                 padding: 8px;
#                 border-bottom: 1px solid #eee;
#             }}

#             .cat {{
#                 color: gray;
#             }}

#             input, button {{
#                 padding: 8px;
#                 margin: 5px;
#                 width: 90%;
#             }}

#             button {{
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#                 cursor: pointer;
#                 border-radius: 6px;
#             }}

#             canvas {{
#                 max-width: 300px;   /* 🔥 FIX SMALL CHART */
#                 margin: auto;
#             }}

#             .ai-box {{
#                 background: #f8fafc;
#                 padding: 10px;
#                 border-left: 4px solid #2563eb;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total Budget (Fixed)</h2>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>
#                 <form action="/add" method="post">
#                     <input name="title" placeholder="Pizza / Uber / Shirt" required><br>
#                     <input name="category" placeholder="Food / Travel / Shopping" required><br>
#                     <input name="amount" type="number" placeholder="Amount" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button>Add Expense</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>📊 Spending Overview</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>🧾 Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>🤖 AI Analysis</h2>
#                 <div class="ai-box">{analysis}</div>
#             </div>

#             <div class="card full">
#                 <h2>💡 Savings Tips</h2>
#                 <div class="ai-box">{savings}</div>
#             </div>

#             <div class="card full">
#                 <h2>📌 Budget Plan</h2>
#                 <div class="ai-box">{budget}</div>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{
#                         data: {values}
#                     }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# @app.post("/add")
# def add(
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     add_expense(title, category, amount, expense_date)

#     return HTMLResponse("""
#         <h2>✅ Expense Added</h2>
#         <a href="/">Go Back Dashboard</a>
#     """)










# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔹 HOME (SECURE DASHBOARD)
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     # 🔐 Token read
#     token = request.headers.get("Authorization")

#     if not token:
#         return HTMLResponse("<h2>❌ Please login first</h2>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h2>❌ Invalid token</h2>")

#     try:
#         # ✅ USER-SPECIFIC DATA
#         expenses = get_expenses(user_email)

#         allowed_categories = ["Food", "Travel", "Shopping"]

#         clean_expenses = []
#         for e in expenses:
#             cat = str(e.get("category", "")).title()

#             if cat not in allowed_categories:
#                 continue

#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": cat,
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         total = total_expense(user_email)

#         ai = run_agents(clean_expenses) if clean_expenses else {}

#         analysis = ai.get("analysis", "No analysis")
#         savings = ai.get("savings", "No savings")
#         budget = ai.get("budget", "No budget")

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     category_data = {
#         "Food": 0,
#         "Travel": 0,
#         "Shopping": 0
#     }

#     for e in clean_expenses:
#         cat = e["category"]
#         if cat in category_data:
#             category_data[cat] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     expense_cards = ""
#     for e in clean_expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="cat">{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin: 0;
#                 background: #eef2f7;
#             }}

#             .header {{
#                 background: #111827;
#                 color: white;
#                 padding: 15px;
#                 text-align: center;
#             }}

#             .container {{
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 15px;
#                 padding: 15px;
#             }}

#             .card {{
#                 background: white;
#                 padding: 15px;
#                 border-radius: 12px;
#                 box-shadow: 0 2px 8px rgba(0,0,0,0.1);
#             }}

#             .full {{
#                 grid-column: span 2;
#             }}

#             .big {{
#                 font-size: 28px;
#                 font-weight: bold;
#                 color: #2563eb;
#             }}

#             .expense {{
#                 display: flex;
#                 justify-content: space-between;
#                 padding: 8px;
#                 border-bottom: 1px solid #eee;
#             }}

#             .cat {{
#                 color: gray;
#             }}

#             input, button {{
#                 padding: 8px;
#                 margin: 5px;
#                 width: 90%;
#             }}

#             button {{
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#                 cursor: pointer;
#                 border-radius: 6px;
#             }}

#             canvas {{
#                 max-width: 300px;
#                 margin: auto;
#             }}

#             .ai-box {{
#                 background: #f8fafc;
#                 padding: 10px;
#                 border-left: 4px solid #2563eb;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#             <p>Logged in as: {user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total Expense</h2>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>
#                 <form action="/add" method="post">
#                     <input name="title" required><br>
#                     <input name="category" required><br>
#                     <input name="amount" type="number" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button>Add</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>📊 Chart</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>🧾 Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>🤖 AI</h2>
#                 <div class="ai-box">{analysis}</div>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{ data: {values} }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # 🔹 SECURE ADD
# # =========================
# @app.post("/add")
# def add(
#     request: Request,
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     token = request.headers.get("Authorization")

#     if not token:
#         return HTMLResponse("<h3>❌ Login required</h3>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h3>❌ Invalid token</h3>")

#     add_expense(title, category, amount, expense_date, user_email)

#     return HTMLResponse("""
#         <h2>✅ Expense Added</h2>
#         <a href="/">Go Back</a>
#     """)













# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔹 HOME (SECURE DASHBOARD)
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     # 🔐 Token read (UPDATED 🔥)
#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return HTMLResponse("<h2>❌ Please login first</h2>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h2>❌ Invalid token</h2>")

#     try:
#         expenses = get_expenses(user_email)

#         allowed_categories = ["Food", "Travel", "Shopping"]

#         clean_expenses = []
#         for e in expenses:
#             cat = str(e.get("category", "")).title()

#             if cat not in allowed_categories:
#                 continue

#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": cat,
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         total = total_expense(user_email)

#         ai = run_agents(clean_expenses) if clean_expenses else {}

#         analysis = ai.get("analysis", "No analysis")
#         savings = ai.get("savings", "No savings")
#         budget = ai.get("budget", "No budget")

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = "AI Error"
#         savings = "AI Error"
#         budget = str(e)

#     category_data = {
#         "Food": 0,
#         "Travel": 0,
#         "Shopping": 0
#     }

#     for e in clean_expenses:
#         cat = e["category"]
#         if cat in category_data:
#             category_data[cat] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     expense_cards = ""
#     for e in clean_expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="cat">{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin: 0;
#                 background: #eef2f7;
#             }}
#             .header {{
#                 background: #111827;
#                 color: white;
#                 padding: 15px;
#                 text-align: center;
#             }}
#             .container {{
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 15px;
#                 padding: 15px;
#             }}
#             .card {{
#                 background: white;
#                 padding: 15px;
#                 border-radius: 12px;
#                 box-shadow: 0 2px 8px rgba(0,0,0,0.1);
#             }}
#             .full {{
#                 grid-column: span 2;
#             }}
#             .big {{
#                 font-size: 28px;
#                 font-weight: bold;
#                 color: #2563eb;
#             }}
#             .expense {{
#                 display: flex;
#                 justify-content: space-between;
#                 padding: 8px;
#                 border-bottom: 1px solid #eee;
#             }}
#             .cat {{
#                 color: gray;
#             }}
#             input, button {{
#                 padding: 8px;
#                 margin: 5px;
#                 width: 90%;
#             }}
#             button {{
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#                 cursor: pointer;
#                 border-radius: 6px;
#             }}
#             canvas {{
#                 max-width: 300px;
#                 margin: auto;
#             }}
#             .ai-box {{
#                 background: #f8fafc;
#                 padding: 10px;
#                 border-left: 4px solid #2563eb;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#             <p>Logged in as: {user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total Expense</h2>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>
#                 <form action="/add" method="post">
#                     <input name="title" required><br>
#                     <input name="category" required><br>
#                     <input name="amount" type="number" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button>Add</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>📊 Chart</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>🧾 Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>🤖 AI</h2>
#                 <div class="ai-box">{analysis}</div>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{ data: {values} }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # 🔹 SECURE ADD
# # =========================
# @app.post("/add")
# def add(
#     request: Request,
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     # 🔐 SAME CHANGE HERE 🔥
#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return HTMLResponse("<h3>❌ Login required</h3>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h3>❌ Invalid token</h3>")

#     add_expense(title, category, amount, expense_date, user_email)

#     return HTMLResponse("""
#         <h2>✅ Expense Added</h2>
#         <a href="/">Go Back</a>
#     """)











# helpfull code dont delete


# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔹 HOME (SECURE DASHBOARD)
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     # 🔐 TOKEN (HEADER + URL)
#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return HTMLResponse("<h2>❌ Please login first</h2>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h2>❌ Invalid token</h2>")

#     try:
#         expenses = get_expenses(user_email)

#         allowed_categories = ["Food", "Travel", "Shopping"]

#         clean_expenses = []
#         for e in expenses:
#             cat = str(e.get("category", "")).title()

#             if cat not in allowed_categories:
#                 continue

#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": cat,
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         total = total_expense(user_email)

#         ai = run_agents(clean_expenses) if clean_expenses else {}

#         analysis = ai.get("analysis", "No analysis")

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = str(e)

#     category_data = {
#         "Food": 0,
#         "Travel": 0,
#         "Shopping": 0
#     }

#     for e in clean_expenses:
#         cat = e["category"]
#         if cat in category_data:
#             category_data[cat] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     expense_cards = ""
#     for e in clean_expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="cat">{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     # 🔥 IMPORTANT FIX: TOKEN FORM MEIN PASS KARO
#     html = f"""
#     <html>
#     <head>
#         <title>Expense Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin: 0;
#                 background: #eef2f7;
#             }}
#             .header {{
#                 background: #111827;
#                 color: white;
#                 padding: 15px;
#                 text-align: center;
#             }}
#             .container {{
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 15px;
#                 padding: 15px;
#             }}
#             .card {{
#                 background: white;
#                 padding: 15px;
#                 border-radius: 12px;
#             }}
#             .full {{
#                 grid-column: span 2;
#             }}
#             .big {{
#                 font-size: 28px;
#                 color: blue;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense Dashboard</h1>
#             <p>{user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total</h2>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>

#                 <!-- 🔥 TOKEN FIX -->
#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title" required><br>
#                     <input name="category" placeholder="Food/Travel" required><br>
#                     <input name="amount" type="number" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button>Add</button>
#                 </form>

#             </div>

#             <div class="card full">
#                 <h2>Chart</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>AI</h2>
#                 <p>{analysis}</p>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{ data: {values} }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # 🔹 ADD EXPENSE (SECURE)
# # =========================
# @app.post("/add")
# def add(
#     request: Request,
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return HTMLResponse("<h3>❌ Login required</h3>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h3>❌ Invalid token</h3>")

#     add_expense(title, category, amount, expense_date, user_email)

#     return HTMLResponse(f"""
#         <h2>✅ Expense Added</h2>
#         <a href="/?token={token}">Go Back</a>
#     """)



# ...........................................







# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense
# from auth.jwt_handler import decode_access_token
# import requests

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # 🔐 LOGIN PAGE
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return """
#     <html>
#     <head>
#         <title>Login</title>
#         <style>
#             body {
#                 display:flex; justify-content:center; align-items:center;
#                 height:100vh; background:#f1f5f9; font-family:Arial;
#             }
#             .card {
#                 background:white; padding:30px; border-radius:12px;
#                 width:300px; text-align:center;
#                 box-shadow:0 8px 20px rgba(0,0,0,0.1);
#             }
#             input {
#                 width:100%; padding:10px; margin:10px 0;
#                 border:1px solid #ddd; border-radius:6px;
#             }
#             button {
#                 width:100%; padding:10px;
#                 background:#2563eb; color:white;
#                 border:none; border-radius:6px;
#             }
#         </style>
#     </head>
#     <body>
#         <form class="card" method="post" action="/do-login">
#             <h2>💰 Expense AI</h2>
#             <input name="email" placeholder="Email" required />
#             <input name="password" type="password" placeholder="Password" required />
#             <button>Login</button>
#         </form>
#     </body>
#     </html>
#     """


# # 🔐 LOGIN LOGIC
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     res = requests.post(
#         "http://127.0.0.1:8000/auth/login",
#         json={"email": email, "password": password}
#     ).json()

#     token = res.get("access_token")

#     if not token:
#         return HTMLResponse("<h3>❌ Login Failed</h3>")

#     return RedirectResponse(f"/?token={token}", status_code=302)


# # 📊 DASHBOARD
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h3>❌ Invalid Token</h3>")

#     expenses = get_expenses(user_email)
#     total = total_expense(user_email)

#     category_data = {"Food":0, "Travel":0, "Shopping":0}
#     cards = ""

#     for e in expenses:
#         cat = str(e.get("category","")).title()
#         amt = float(e.get("amount") or 0)

#         if cat in category_data:
#             category_data[cat] += amt

#         cards += f"""
#         <div style="display:flex;justify-content:space-between;padding:6px;border-bottom:1px solid #eee">
#             <span>{e['title']}</span>
#             <span>{cat}</span>
#             <span>Rs {amt}</span>
#         </div>
#         """

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     return HTMLResponse(f"""
#     <html>
#     <head>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
#         <style>
#             body {{font-family:Arial;background:#eef2f7;margin:0;}}
#             .header {{background:#111827;color:white;padding:15px;text-align:center;}}
#             .container {{display:grid;grid-template-columns:1fr 1fr;gap:15px;padding:15px;}}
#             .card {{background:white;padding:15px;border-radius:10px;}}
#             .full {{grid-column:span 2;}}
#             canvas {{max-width:250px;margin:auto;}}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h2>💰 Dashboard</h2>
#             <p>{user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h3>Total</h3>
#                 <h2>Rs {total}</h2>
#             </div>

#             <div class="card">
#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title" required><br>
#                     <input name="category" placeholder="Food/Travel/Shopping" required><br>
#                     <input name="amount" type="number" required><br>
#                     <input name="expense_date" type="date" required><br>
#                     <button>Add</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 {cards}
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type:'doughnut',
#                 data:{{labels:{labels}, datasets:[{{data:{values}}}]}}
#             }});
#         </script>

#     </body>
#     </html>
#     """)


# # ➕ ADD EXPENSE
# @app.post("/add")
# def add(
#     request: Request,
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     add_expense(title, category, amount, expense_date, user_email)

#     return RedirectResponse(f"/?token={token}", status_code=302)












# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔐 LOGIN PAGE
# # =========================
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return HTMLResponse("""
#     <html>
#     <head>
#         <title>Login</title>
#         <style>
#             body {
#                 font-family: Arial;
#                 background: #f4f6f9;
#                 display: flex;
#                 justify-content: center;
#                 align-items: center;
#                 height: 100vh;
#             }

#             .card {
#                 background: white;
#                 padding: 30px;
#                 border-radius: 12px;
#                 box-shadow: 0 4px 10px rgba(0,0,0,0.1);
#                 width: 300px;
#             }

#             input {
#                 width: 100%;
#                 padding: 10px;
#                 margin: 10px 0;
#             }

#             button {
#                 width: 100%;
#                 padding: 10px;
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#                 border-radius: 6px;
#             }
#         </style>
#     </head>

#     <body>
#         <div class="card">
#             <h2>🔐 Login</h2>

#             <form action="/do-login" method="post">
#                 <input name="email" placeholder="Email" required>
#                 <input name="password" type="password" placeholder="Password" required>
#                 <button>Login</button>
#             </form>
#         </div>
#     </body>
#     </html>
#     """)


# # =========================
# # 🔐 LOGIN HANDLE
# # =========================
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     import requests

#     res = requests.post("http://127.0.0.1:8000/auth/login", json={
#         "email": email,
#         "password": password
#     })

#     if res.status_code != 200:
#         return HTMLResponse("<h3>❌ Login Failed</h3>")

#     token = res.json()["access_token"]

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🏠 DASHBOARD
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h2>❌ Invalid token</h2>")

#     try:
#         expenses = get_expenses(user_email)

#         allowed_categories = ["Food", "Travel", "Shopping"]

#         clean_expenses = []
#         for e in expenses:
#             cat = str(e.get("category", "")).title()

#             if cat not in allowed_categories:
#                 continue

#             clean_expenses.append({
#                 "title": str(e.get("title", "")),
#                 "category": cat,
#                 "amount": float(e.get("amount") or 0),
#                 "expense_date": str(e.get("expense_date", ""))
#             })

#         total = total_expense(user_email)

#         ai = run_agents(clean_expenses) if clean_expenses else {}

#         analysis = ai.get("analysis", "No analysis")
#         savings = ai.get("savings", "No savings")
#         budget = ai.get("budget", "No budget")

#     except Exception as e:
#         clean_expenses = []
#         total = 0
#         analysis = str(e)
#         savings = "Error"
#         budget = "Error"

#     category_data = {
#         "Food": 0,
#         "Travel": 0,
#         "Shopping": 0
#     }

#     for e in clean_expenses:
#         category_data[e["category"]] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     expense_cards = ""
#     for e in clean_expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="cat">{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <title>Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: 'Segoe UI';
#                 margin: 0;
#                 background: #f4f6f9;
#             }}

#             .header {{
#                 background: #2563eb;
#                 color: white;
#                 padding: 20px;
#                 text-align: center;
#             }}

#             .container {{
#                 display: grid;
#                 grid-template-columns: 1fr 1fr;
#                 gap: 20px;
#                 padding: 20px;
#             }}

#             .card {{
#                 background: white;
#                 padding: 20px;
#                 border-radius: 10px;
#             }}

#             .full {{
#                 grid-column: span 2;
#             }}

#             input, select {{
#                 width: 100%;
#                 padding: 10px;
#                 margin: 5px 0;
#             }}

#             button {{
#                 width: 100%;
#                 padding: 10px;
#                 background: #2563eb;
#                 color: white;
#                 border: none;
#             }}

#             canvas {{
#                 max-width: 250px;
#                 margin: auto;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense Dashboard</h1>
#             <p>{user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total</h2>
#                 <h1>Rs {total}</h1>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>

#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title" required>

#                     <select name="category" required>
#                         <option value="">Select Category</option>
#                         <option value="Food">Food</option>
#                         <option value="Travel">Travel</option>
#                         <option value="Shopping">Shopping</option>
#                     </select>

#                     <input name="amount" type="number" required>
#                     <input name="expense_date" type="date" required>

#                     <button>Add</button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>Chart</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>AI Analysis</h2>
#                 <p>{analysis}</p>
#             </div>

#             <div class="card full">
#                 <h2>Savings Tips</h2>
#                 <p>{savings}</p>
#             </div>

#             <div class="card full">
#                 <h2>Budget Plan</h2>
#                 <p>{budget}</p>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{ data: {values} }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # ➕ ADD EXPENSE
# # =========================
# @app.post("/add")
# def add(
#     request: Request,
#     title: str = Form(...),
#     category: str = Form(...),
#     amount: float = Form(...),
#     expense_date: str = Form(...)
# ):
#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return HTMLResponse("<h3>❌ Login required</h3>")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("<h3>❌ Invalid token</h3>")

#     add_expense(title, category, amount, expense_date, user_email)

#     return HTMLResponse(f"""
#         <h2>✅ Expense Added</h2>
#         <a href="/?token={token}">Go Back</a>
#     """)

# ...............................
# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense, delete_all_expenses, delete_expense_by_id
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# import requests

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔐 LOGIN PAGE
# # =========================
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return HTMLResponse("""
#     <html>
#     <body style="font-family:Arial;display:flex;justify-content:center;align-items:center;height:100vh;background:#f4f6f9;">
#         <form action="/do-login" method="post" style="background:white;padding:30px;border-radius:10px;">
#             <h2>Login</h2>
#             <input name="email" placeholder="Email" required><br><br>
#             <input name="password" type="password" placeholder="Password" required><br><br>
#             <button style="padding:10px;background:#2563eb;color:white;border:none;">Login</button>
#         </form>
#     </body>
#     </html>
#     """)


# # =========================
# # 🔐 LOGIN HANDLE
# # =========================
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     res = requests.post("http://127.0.0.1:8000/auth/login", json={
#         "email": email,
#         "password": password
#     })

#     if res.status_code != 200:
#         return HTMLResponse("❌ Login Failed")

#     token = res.json()["access_token"]

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🏠 DASHBOARD
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("❌ Invalid token")

#     expenses = get_expenses(user_email)
#     total = total_expense(user_email)

#     ai = run_agents(expenses) if expenses else {}
#     analysis = ai.get("analysis", "")
#     savings = ai.get("savings", "")
#     budget = ai.get("budget", "")

#     expense_cards = ""
#     for e in expenses:
#         expense_cards += f"""
#         <div style="display:flex;justify-content:space-between;padding:8px;border-bottom:1px solid #eee;">
#             <span>{e['title']}</span>
#             <span>{e['category']}</span>
#             <span>Rs {e['amount']}</span>

#             <!-- ❌ DELETE ONE -->
#             <form action="/delete/{e['id']}?token={token}" method="post">
#                 <button style="background:red;color:white;border:none;">X</button>
#             </form>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
#     </head>

#     <body style="font-family:Arial;background:#f4f6f9;">

#         <h1 style="text-align:center;">💰 Expense Dashboard</h1>
#         <p style="text-align:center;">{user_email}</p>

#         <div style="display:flex;gap:20px;padding:20px;">

#             <div style="background:white;padding:20px;">
#                 <h2>Total</h2>
#                 <h1>Rs {total}</h1>
#             </div>

#             <div style="background:white;padding:20px;">
#                 <h2>Add Expense</h2>

#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title"><br><br>

#                     <select name="category">
#                         <option>Food</option>
#                         <option>Travel</option>
#                         <option>Shopping</option>
#                     </select><br><br>

#                     <input name="amount" type="number"><br><br>
#                     <input name="expense_date" type="date"><br><br>

#                     <button>Add</button>
#                 </form>

#                 <!-- 🗑 DELETE ALL -->
#                 <form action="/delete-all?token={token}" method="post">
#                     <button style="background:red;color:white;margin-top:10px;">
#                         Delete All (New Month)
#                     </button>
#                 </form>

#             </div>

#         </div>

#         <div style="background:white;margin:20px;padding:20px;">
#             <h2>Expenses</h2>
#             {expense_cards}
#         </div>

#         <div style="background:white;margin:20px;padding:20px;">
#             <h2>AI Analysis</h2>
#             <p>{analysis}</p>

#             <h2>Savings</h2>
#             <p>{savings}</p>

#             <h2>Budget</h2>
#             <p>{budget}</p>
#         </div>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # ➕ ADD
# # =========================
# @app.post("/add")
# def add(request: Request, title: str = Form(...), category: str = Form(...), amount: float = Form(...), expense_date: str = Form(...)):

#     token = request.query_params.get("token")

#     if not token:
#         return HTMLResponse("❌ Login required")

#     user_email = decode_access_token(token)

#     add_expense(title, category, amount, expense_date, user_email)

#     return HTMLResponse(f"<a href='/?token={token}'>Back</a>")


# # =========================
# # ❌ DELETE ONE
# # =========================
# @app.post("/delete/{expense_id}")
# def delete_one(expense_id: int, request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_expense_by_id(expense_id, user_email)

#     return HTMLResponse(f"<a href='/?token={token}'>Back</a>")


# # =========================
# # 🗑 DELETE ALL
# # =========================
# @app.post("/delete-all")
# def delete_all(request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_all_expenses(user_email)

#     return HTMLResponse(f"<a href='/?token={token}'>Back</a>")









# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense, delete_all_expenses, delete_expense_by_id
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# import requests

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔐 LOGIN PAGE
# # =========================
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return HTMLResponse("""
#     <html>
#     <head>
#         <style>
#             body {
#                 font-family: 'Segoe UI';
#                 display:flex;
#                 justify-content:center;
#                 align-items:center;
#                 height:100vh;
#                 background:#f1f5f9;
#             }
#             .box {
#                 background:white;
#                 padding:30px;
#                 border-radius:12px;
#                 box-shadow:0 4px 10px rgba(0,0,0,0.1);
#                 width:300px;
#             }
#             input {
#                 width:100%;
#                 padding:10px;
#                 margin:10px 0;
#                 border-radius:6px;
#                 border:1px solid #ccc;
#             }
#             button {
#                 width:100%;
#                 padding:10px;
#                 background:#2563eb;
#                 color:white;
#                 border:none;
#                 border-radius:6px;
#             }
#         </style>
#     </head>

#     <body>
#         <form class="box" action="/do-login" method="post">
#             <h2>🔐 Login</h2>
#             <input name="email" placeholder="Email" required>
#             <input name="password" type="password" placeholder="Password" required>
#             <button>Login</button>
#         </form>
#     </body>
#     </html>
#     """)


# # =========================
# # 🔐 LOGIN HANDLE
# # =========================
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     res = requests.post("http://127.0.0.1:8000/auth/login", json={
#         "email": email,
#         "password": password
#     })

#     if res.status_code != 200:
#         return HTMLResponse("<h3>❌ Login Failed</h3>")

#     token = res.json()["access_token"]

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🏠 DASHBOARD
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("❌ Invalid token")

#     expenses = get_expenses(user_email)
#     total = total_expense(user_email)

#     ai = run_agents(expenses) if expenses else {}
#     analysis = ai.get("analysis", "")
#     savings = ai.get("savings", "")
#     budget = ai.get("budget", "")

#     # CATEGORY DATA
#     category_data = {"Food": 0, "Travel": 0, "Shopping": 0}
#     for e in expenses:
#         if e["category"] in category_data:
#             category_data[e["category"]] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     # EXPENSE LIST
#     expense_cards = ""
#     for e in expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span class="badge">{e['category']}</span>
#             <span>Rs {e['amount']}</span>

#             <form action="/delete/{e['id']}?token={token}" method="post">
#                 <button class="delete">X</button>
#             </form>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: 'Segoe UI';
#                 margin:0;
#                 background:#f1f5f9;
#             }}

#             .header {{
#                 background:linear-gradient(135deg,#2563eb,#1e3a8a);
#                 color:white;
#                 padding:20px;
#                 text-align:center;
#             }}

#             .container {{
#                 display:grid;
#                 grid-template-columns:1fr 1fr;
#                 gap:20px;
#                 padding:20px;
#             }}

#             .card {{
#                 background:white;
#                 padding:20px;
#                 border-radius:12px;
#                 box-shadow:0 4px 10px rgba(0,0,0,0.08);
#             }}

#             .full {{
#                 grid-column:span 2;
#             }}

#             .big {{
#                 font-size:32px;
#                 color:#2563eb;
#             }}

#             input, select {{
#                 width:100%;
#                 padding:10px;
#                 margin:8px 0;
#                 border-radius:6px;
#                 border:1px solid #ccc;
#             }}

#             button {{
#                 background:#2563eb;
#                 color:white;
#                 border:none;
#                 padding:10px;
#                 border-radius:6px;
#                 width:100%;
#                 cursor:pointer;
#             }}

#             .delete {{
#                 background:red;
#                 width:auto;
#                 padding:5px 10px;
#             }}

#             .expense {{
#                 display:flex;
#                 justify-content:space-between;
#                 align-items:center;
#                 padding:10px;
#                 border-bottom:1px solid #eee;
#             }}

#             .badge {{
#                 background:#e0e7ff;
#                 padding:4px 8px;
#                 border-radius:6px;
#                 font-size:12px;
#             }}

#             canvas {{
#                 max-width:400px;
#                 margin:auto;
#             }}

#             .ai-box {{
#                 background:#f8fafc;
#                 padding:10px;
#                 margin:10px 0;
#                 border-left:4px solid #2563eb;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense Dashboard</h1>
#             <p>{user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h2>Total Expense</h2>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h2>Add Expense</h2>

#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title" required>

#                     <select name="category">
#                         <option>Food</option>
#                         <option>Travel</option>
#                         <option>Shopping</option>
#                     </select>

#                     <input name="amount" type="number" required>
#                     <input name="expense_date" type="date" required>

#                     <button>Add</button>
#                 </form>

#                 <form action="/delete-all?token={token}" method="post">
#                     <button style="background:red;margin-top:10px;">
#                         🗑 New Month
#                     </button>
#                 </form>
#             </div>

#             <div class="card full">
#                 <h2>📊 Chart</h2>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h2>🧾 Expenses</h2>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h2>🤖 AI Insights</h2>

#                 <div class="ai-box"><b>Analysis:</b> {analysis}</div>
#                 <div class="ai-box"><b>Savings:</b> {savings}</div>
#                 <div class="ai-box"><b>Budget:</b> {budget}</div>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{
#                         data: {values}
#                     }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # ➕ ADD
# # =========================
# @app.post("/add")
# def add(request: Request, title: str = Form(...), category: str = Form(...), amount: float = Form(...), expense_date: str = Form(...)):

#     token = request.query_params.get("token")

#     if not token:
#         return HTMLResponse("❌ Login required")

#     user_email = decode_access_token(token)

#     add_expense(title, category, amount, expense_date, user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # ❌ DELETE ONE
# # =========================
# @app.post("/delete/{expense_id}")
# def delete_one(expense_id: int, request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_expense_by_id(expense_id, user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🗑 DELETE ALL
# # =========================
# @app.post("/delete-all")
# def delete_all(request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_all_expenses(user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)




# upgrade code
# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense
# from agents import run_agents, detect_category
# from auth.jwt_handler import decode_access_token

# import requests

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔐 LOGIN PAGE
# # =========================
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return HTMLResponse("""
#     <html>
#     <body style="font-family:Arial;background:#eef2f7;display:flex;justify-content:center;align-items:center;height:100vh;">
#         <form action="/do-login" method="post" style="background:white;padding:30px;border-radius:10px;width:300px;">
#             <h2 style="text-align:center;">Login</h2>
#             <input name="email" placeholder="Email" required style="width:100%;padding:10px;"><br><br>
#             <input name="password" type="password" placeholder="Password" required style="width:100%;padding:10px;"><br><br>
#             <button style="width:100%;padding:10px;background:#2563eb;color:white;border:none;">Login</button>
#         </form>
#     </body>
#     </html>
#     """)


# # =========================
# # 🔐 LOGIN HANDLE
# # =========================
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     res = requests.post("http://127.0.0.1:8000/auth/login", json={
#         "email": email,
#         "password": password
#     })

#     if res.status_code != 200:
#         return HTMLResponse("❌ Login Failed")

#     token = res.json()["access_token"]

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🏠 DASHBOARD
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("❌ Invalid token")

#     expenses = get_expenses(user_email)
#     total = total_expense(user_email)

#     ai = run_agents(expenses)

#     expense_cards = ""
#     for e in expenses:
#         expense_cards += f"""
#         <div style="display:flex;justify-content:space-between;padding:10px;border-bottom:1px solid #eee;">
#             <span>{e['title']}</span>
#             <span>{e['category']}</span>
#             <span>Rs {e['amount']}</span>
#         </div>
#         """

#     html = f"""
#     <html>
#     <body style="font-family:Arial;background:#eef2f7;">

#         <h1 style="text-align:center;">💰 AI Expense Dashboard</h1>
#         <p style="text-align:center;">{user_email}</p>

#         <div style="display:flex;gap:20px;padding:20px;">

#             <div style="background:white;padding:20px;border-radius:10px;">
#                 <h2>Total</h2>
#                 <h1>Rs {total}</h1>
#             </div>

#             <div style="background:white;padding:20px;border-radius:10px;">
#                 <h2>Add Expense</h2>

#                 <!-- 🔥 AUTO CATEGORY -->
#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Pizza / Uber / Shirt" required><br><br>
#                     <input name="amount" type="number" required><br><br>
#                     <input name="expense_date" type="date" required><br><br>
#                     <button>Add</button>
#                 </form>
#             </div>

#         </div>

#         <div style="background:white;margin:20px;padding:20px;border-radius:10px;">
#             <h2>Expenses</h2>
#             {expense_cards}
#         </div>

#         <div style="background:white;margin:20px;padding:20px;border-radius:10px;">
#             <h2>AI Analysis</h2>
#             <p>{ai['analysis']}</p>

#             <h2>Savings Tips</h2>
#             <p>{ai['savings']}</p>

#             <h2>Budget Plan</h2>
#             <pre>{ai['budget']}</pre>
#         </div>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # ➕ ADD (AUTO CATEGORY)
# # =========================
# @app.post("/add")
# def add(request: Request,
#         title: str = Form(...),
#         amount: float = Form(...),
#         expense_date: str = Form(...)):

#     token = request.query_params.get("token")

#     if not token:
#         return HTMLResponse("❌ Login required")

#     user_email = decode_access_token(token)

#     # 🔥 AUTO CATEGORY HERE
#     category = detect_category(title)

#     add_expense(title, category, amount, expense_date, user_email)

#     return HTMLResponse(f"<script>window.location='/?token={token}'</script>")







# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense, delete_all_expenses, delete_expense_by_id
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# import requests

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔐 LOGIN PAGE (PRO UI)
# # =========================
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return HTMLResponse("""
#     <html>
#     <head>
#         <title>Login</title>
#         <style>
#             body {
#                 font-family: Arial;
#                 background: linear-gradient(to right, #2563eb, #1e3a8a);
#                 display:flex;
#                 justify-content:center;
#                 align-items:center;
#                 height:100vh;
#                 margin:0;
#             }
#             .box {
#                 background:white;
#                 padding:30px;
#                 border-radius:12px;
#                 width:300px;
#                 box-shadow:0 4px 20px rgba(0,0,0,0.2);
#             }
#             input {
#                 width:100%;
#                 padding:10px;
#                 margin:8px 0;
#             }
#             button {
#                 width:100%;
#                 padding:10px;
#                 background:#2563eb;
#                 color:white;
#                 border:none;
#                 border-radius:6px;
#                 cursor:pointer;
#             }
#         </style>
#     </head>
#     <body>
#         <form class="box" action="/do-login" method="post">
#             <h2>Login</h2>
#             <input name="email" placeholder="Email" required>
#             <input name="password" type="password" placeholder="Password" required>
#             <button>Login</button>
#         </form>
#     </body>
#     </html>
#     """)


# # =========================
# # 🔐 LOGIN HANDLE
# # =========================
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     res = requests.post("http://127.0.0.1:8000/auth/login", json={
#         "email": email,
#         "password": password
#     })

#     if res.status_code != 200:
#         return HTMLResponse("❌ Login Failed")

#     token = res.json()["access_token"]
#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🏠 DASHBOARD
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("❌ Invalid token")

#     # 🔍 SEARCH FEATURE
#     search = request.query_params.get("search")

#     expenses = get_expenses(user_email)

#     if search:
#         expenses = [e for e in expenses if search.lower() in e["category"].lower()]

#     total = total_expense(user_email)

#     # 💰 BUDGET SYSTEM
#     monthly_budget = 5000
#     remaining = monthly_budget - total

#     # 🤖 AI
#     ai = run_agents(expenses) if expenses else {}
#     analysis = ai.get("analysis", "")
#     savings = ai.get("savings", "")
#     budget = ai.get("budget", "")

#     # 📊 CATEGORY DATA
#     category_data = {"Food": 0, "Travel": 0, "Shopping": 0}
#     for e in expenses:
#         if e["category"] in category_data:
#             category_data[e["category"]] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     # 🧾 EXPENSE LIST
#     expense_cards = ""
#     for e in expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span>{e['category']}</span>
#             <span>Rs {e['amount']}</span>

#             <form action="/delete/{e['id']}?token={token}" method="post">
#                 <button class="delete">X</button>
#             </form>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <title>Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin:0;
#                 background:#eef2f7;
#             }}
#             .header {{
#                 background:#111827;
#                 color:white;
#                 padding:15px;
#                 text-align:center;
#             }}
#             .container {{
#                 display:grid;
#                 grid-template-columns:1fr 1fr 1fr;
#                 gap:15px;
#                 padding:15px;
#             }}
#             .card {{
#                 background:white;
#                 padding:15px;
#                 border-radius:12px;
#                 box-shadow:0 2px 8px rgba(0,0,0,0.1);
#             }}
#             .full {{
#                 grid-column: span 3;
#             }}
#             .big {{
#                 font-size:24px;
#                 color:#2563eb;
#             }}
#             input, select, button {{
#                 padding:8px;
#                 margin:5px 0;
#                 width:100%;
#             }}
#             button {{
#                 background:#2563eb;
#                 color:white;
#                 border:none;
#                 border-radius:6px;
#             }}
#             .delete {{
#                 background:red;
#             }}
#             .expense {{
#                 display:flex;
#                 justify-content:space-between;
#                 padding:8px;
#                 border-bottom:1px solid #eee;
#             }}
#             canvas {{
#                 max-width:250px;
#                 margin:auto;
#             }}
#             .warn {{
#                 color:red;
#                 font-weight:bold;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#             <p>{user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h3>Budget</h3>
#                 <div class="big">Rs {monthly_budget}</div>
#             </div>

#             <div class="card">
#                 <h3>Spent</h3>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h3>Remaining</h3>
#                 <div class="big {'warn' if remaining < 0 else ''}">Rs {remaining}</div>
#             </div>

#             <div class="card full">
#                 <h3>🔍 Search</h3>
#                 <form method="get">
#                     <input name="search" placeholder="Food / Travel / Shopping">
#                     <input type="hidden" name="token" value="{token}">
#                     <button>Search</button>
#                 </form>
#             </div>

#             <div class="card">
#                 <h3>Add Expense</h3>
#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title">
#                     <select name="category">
#                         <option>Food</option>
#                         <option>Travel</option>
#                         <option>Shopping</option>
#                     </select>
#                     <input name="amount" type="number">
#                     <input name="expense_date" type="date">
#                     <button>Add</button>
#                 </form>

#                 <form action="/delete-all?token={token}" method="post">
#                     <button class="delete">Delete All</button>
#                 </form>
#             </div>

#             <div class="card">
#                 <h3>📊 Chart</h3>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h3>Expenses {f"(Filtered: {search})" if search else ""}</h3>
#                 {expense_cards}
#             </div>

#             <div class="card full">
#                 <h3>🤖 AI Analysis</h3>
#                 <p>{analysis}</p>
#                 <p>{savings}</p>
#                 <p>{budget}</p>
#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{ data: {values} }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # ➕ ADD
# # =========================
# @app.post("/add")
# def add(request: Request, title: str = Form(...), category: str = Form(...), amount: float = Form(...), expense_date: str = Form(...)):

#     token = request.query_params.get("token")

#     if not token:
#         return HTMLResponse("❌ Login required")

#     user_email = decode_access_token(token)

#     add_expense(title, category, amount, expense_date, user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # ❌ DELETE ONE
# # =========================
# @app.post("/delete/{expense_id}")
# def delete_one(expense_id: int, request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_expense_by_id(expense_id, user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🗑 DELETE ALL
# # =========================
# @app.post("/delete-all")
# def delete_all(request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_all_expenses(user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)






# from auth.auth import router as auth_router
# from fastapi import FastAPI, Form, Request
# from fastapi.responses import HTMLResponse, RedirectResponse

# from database import get_expenses, add_expense, total_expense, delete_all_expenses, delete_expense_by_id
# from agents import run_agents
# from auth.jwt_handler import decode_access_token

# import requests

# app = FastAPI()
# app.include_router(auth_router, prefix="/auth")


# # =========================
# # 🔐 LOGIN PAGE
# # =========================
# @app.get("/login", response_class=HTMLResponse)
# def login_page():
#     return HTMLResponse("""
#     <html>
#     <head>
#         <title>Login</title>
#         <style>
#             body {
#                 font-family: Arial;
#                 background: linear-gradient(to right, #2563eb, #1e3a8a);
#                 display:flex;
#                 justify-content:center;
#                 align-items:center;
#                 height:100vh;
#                 margin:0;
#             }
#             .box {
#                 background:white;
#                 padding:30px;
#                 border-radius:12px;
#                 width:300px;
#                 box-shadow:0 4px 20px rgba(0,0,0,0.2);
#             }
#             input {
#                 width:100%;
#                 padding:10px;
#                 margin:8px 0;
#             }
#             button {
#                 width:100%;
#                 padding:10px;
#                 background:#2563eb;
#                 color:white;
#                 border:none;
#                 border-radius:6px;
#                 cursor:pointer;
#             }
#         </style>
#     </head>
#     <body>
#         <form class="box" action="/do-login" method="post">
#             <h2>Login</h2>
#             <input name="email" placeholder="Email" required>
#             <input name="password" type="password" placeholder="Password" required>
#             <button>Login</button>
#         </form>
#     </body>
#     </html>
#     """)


# # =========================
# # 🔐 LOGIN HANDLE
# # =========================
# @app.post("/do-login")
# def do_login(email: str = Form(...), password: str = Form(...)):
#     res = requests.post("http://127.0.0.1:8000/auth/login", json={
#         "email": email,
#         "password": password
#     })

#     if res.status_code != 200:
#         return HTMLResponse("❌ Login Failed")

#     token = res.json()["access_token"]
#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🏠 DASHBOARD
# # =========================
# @app.get("/", response_class=HTMLResponse)
# def home(request: Request):

#     token = request.headers.get("Authorization") or request.query_params.get("token")

#     if not token:
#         return RedirectResponse("/login")

#     token = token.replace("Bearer ", "")
#     user_email = decode_access_token(token)

#     if not user_email:
#         return HTMLResponse("❌ Invalid token")

#     # 🔍 SEARCH
#     search = request.query_params.get("search")

#     expenses = get_expenses(user_email)

#     if search:
#         expenses = [e for e in expenses if search.lower() in e["category"].lower()]

#     total = total_expense(user_email)

#     # 💰 BUDGET
#     monthly_budget = 5000
#     remaining = monthly_budget - total

#     # 🤖 AI AGENTS
#     ai = run_agents(expenses) if expenses else {}

#     analysis = ai.get("analysis", "No analysis available")
#     savings = ai.get("savings", "No savings tips available")
#     budget = ai.get("budget", "No budget plan available")

#     # 📊 CATEGORY DATA
#     category_data = {"Food": 0, "Travel": 0, "Shopping": 0}
#     for e in expenses:
#         if e["category"] in category_data:
#             category_data[e["category"]] += e["amount"]

#     labels = list(category_data.keys())
#     values = list(category_data.values())

#     # 🧾 EXPENSE LIST
#     expense_cards = ""
#     for e in expenses:
#         expense_cards += f"""
#         <div class="expense">
#             <span>{e['title']}</span>
#             <span>{e['category']}</span>
#             <span>Rs {e['amount']}</span>

#             <form action="/delete/{e['id']}?token={token}" method="post">
#                 <button class="delete">X</button>
#             </form>
#         </div>
#         """

#     html = f"""
#     <html>
#     <head>
#         <title>Dashboard</title>
#         <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

#         <style>
#             body {{
#                 font-family: Arial;
#                 margin:0;
#                 background:#eef2f7;
#             }}
#             .header {{
#                 background:#111827;
#                 color:white;
#                 padding:15px;
#                 text-align:center;
#             }}
#             .container {{
#                 display:grid;
#                 grid-template-columns:1fr 1fr 1fr;
#                 gap:15px;
#                 padding:15px;
#             }}
#             .card {{
#                 background:white;
#                 padding:15px;
#                 border-radius:12px;
#                 box-shadow:0 2px 8px rgba(0,0,0,0.1);
#             }}
#             .full {{
#                 grid-column: span 3;
#             }}
#             .big {{
#                 font-size:22px;
#                 color:#2563eb;
#             }}
#             input, select, button {{
#                 padding:8px;
#                 margin:5px 0;
#                 width:100%;
#             }}
#             button {{
#                 background:#2563eb;
#                 color:white;
#                 border:none;
#                 border-radius:6px;
#             }}
#             .delete {{
#                 background:red;
#             }}
#             .expense {{
#                 display:flex;
#                 justify-content:space-between;
#                 padding:8px;
#                 border-bottom:1px solid #eee;
#             }}
#             canvas {{
#                 max-width:220px;
#                 margin:auto;
#             }}
#             .warn {{
#                 color:red;
#                 font-weight:bold;
#             }}
#         </style>
#     </head>

#     <body>

#         <div class="header">
#             <h1>💰 Expense AI Dashboard</h1>
#             <p>{user_email}</p>
#         </div>

#         <div class="container">

#             <div class="card">
#                 <h3>Budget</h3>
#                 <div class="big">Rs {monthly_budget}</div>
#             </div>

#             <div class="card">
#                 <h3>Spent</h3>
#                 <div class="big">Rs {total}</div>
#             </div>

#             <div class="card">
#                 <h3>Remaining</h3>
#                 <div class="big {'warn' if remaining < 0 else ''}">Rs {remaining}</div>
#             </div>

#             <div class="card full">
#                 <h3>🔍 Search</h3>
#                 <form method="get">
#                     <input name="search" placeholder="Food / Travel / Shopping">
#                     <input type="hidden" name="token" value="{token}">
#                     <button>Search</button>
#                 </form>
#             </div>

#             <div class="card">
#                 <h3>Add Expense</h3>
#                 <form action="/add?token={token}" method="post">
#                     <input name="title" placeholder="Title">
#                     <select name="category">
#                         <option>Food</option>
#                         <option>Travel</option>
#                         <option>Shopping</option>
#                     </select>
#                     <input name="amount" type="number">
#                     <input name="expense_date" type="date">
#                     <button>Add</button>
#                 </form>

#                 <form action="/delete-all?token={token}" method="post">
#                     <button class="delete">Delete All</button>
#                 </form>
#             </div>

#             <div class="card">
#                 <h3>📊 Chart</h3>
#                 <canvas id="chart"></canvas>
#             </div>

#             <div class="card full">
#                 <h3>Expenses</h3>
#                 {expense_cards}
#             </div>

#             <!-- 🤖 AI SECTION -->
#             <div class="card full">
#                 <h3>🤖 AI Insights</h3>

#                 <div style="background:#f1f5f9;padding:15px;border-radius:10px;margin-bottom:10px;">
#                     <h4>📊 Analysis</h4>
#                     <p>{analysis}</p>
#                 </div>

#                 <div style="background:#ecfdf5;padding:15px;border-radius:10px;margin-bottom:10px;">
#                     <h4>💡 Savings Tips</h4>
#                     <p>{savings}</p>
#                 </div>

#                 <div style="background:#eff6ff;padding:15px;border-radius:10px;">
#                     <h4>📌 Budget Plan</h4>
#                     <p>{budget}</p>
#                 </div>

#             </div>

#         </div>

#         <script>
#             new Chart(document.getElementById('chart'), {{
#                 type: 'doughnut',
#                 data: {{
#                     labels: {labels},
#                     datasets: [{{ data: {values} }}]
#                 }}
#             }});
#         </script>

#     </body>
#     </html>
#     """

#     return HTMLResponse(html)


# # =========================
# # ➕ ADD
# # =========================
# @app.post("/add")
# def add(request: Request, title: str = Form(...), category: str = Form(...), amount: float = Form(...), expense_date: str = Form(...)):

#     token = request.query_params.get("token")

#     if not token:
#         return HTMLResponse("❌ Login required")

#     user_email = decode_access_token(token)

#     add_expense(title, category, amount, expense_date, user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # ❌ DELETE ONE
# # =========================
# @app.post("/delete/{expense_id}")
# def delete_one(expense_id: int, request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_expense_by_id(expense_id, user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)


# # =========================
# # 🗑 DELETE ALL
# # =========================
# @app.post("/delete-all")
# def delete_all(request: Request):

#     token = request.query_params.get("token")
#     user_email = decode_access_token(token)

#     delete_all_expenses(user_email)

#     return RedirectResponse(url=f"/?token={token}", status_code=302)







from auth.auth import router as auth_router
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from database import get_expenses, add_expense, total_expense, delete_all_expenses, delete_expense_by_id
from agents import run_agents, detect_category
from auth.jwt_handler import decode_access_token

import requests

app = FastAPI()
app.include_router(auth_router, prefix="/auth")


# =========================
# 🔐 LOGIN PAGE
# =========================
@app.get("/login", response_class=HTMLResponse)
def login_page():
    return HTMLResponse("""
    <html>
    <head>
        <title>Login</title>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(to right, #2563eb, #1e3a8a);
                display:flex;
                justify-content:center;
                align-items:center;
                height:100vh;
                margin:0;
            }
            .box {
                background:white;
                padding:30px;
                border-radius:12px;
                width:300px;
                box-shadow:0 4px 20px rgba(0,0,0,0.2);
            }
            input {
                width:100%;
                padding:10px;
                margin:8px 0;
            }
            button {
                width:100%;
                padding:10px;
                background:#2563eb;
                color:white;
                border:none;
                border-radius:6px;
                cursor:pointer;
            }
        </style>
    </head>
    <body>
        <form class="box" action="/do-login" method="post">
            <h2>Login</h2>
            <input name="email" placeholder="Email" required>
            <input name="password" type="password" placeholder="Password" required>
            <button>Login</button>
        </form>
    </body>
    </html>
    """)


# =========================
# 🔐 LOGIN HANDLE
# =========================
@app.post("/do-login")
def do_login(email: str = Form(...), password: str = Form(...)):
    res = requests.post("http://127.0.0.1:8000/auth/login", json={
        "email": email,
        "password": password
    })

    if res.status_code != 200:
        return HTMLResponse("❌ Login Failed")

    token = res.json()["access_token"]
    return RedirectResponse(url=f"/?token={token}", status_code=302)


# =========================
# 🏠 DASHBOARD
# =========================
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    token = request.headers.get("Authorization") or request.query_params.get("token")

    if not token:
        return RedirectResponse("/login")

    token = token.replace("Bearer ", "")
    user_email = decode_access_token(token)

    if not user_email:
        return HTMLResponse("❌ Invalid token")

    search = request.query_params.get("search")

    expenses = get_expenses(user_email)

    if search:
        expenses = [e for e in expenses if search.lower() in e["category"].lower()]

    total = total_expense(user_email)

    monthly_budget = 5000
    remaining = monthly_budget - total

    ai = run_agents(expenses) if expenses else {}

    analysis = ai.get("analysis", "No analysis available")
    savings = ai.get("savings", "No savings tips available")
    budget = ai.get("budget", "No budget plan available")

    category_data = {"Food": 0, "Travel": 0, "Shopping": 0}
    for e in expenses:
        if e["category"] in category_data:
            category_data[e["category"]] += e["amount"]

    labels = list(category_data.keys())
    values = list(category_data.values())

    expense_cards = ""
    for e in expenses:
        expense_cards += f"""
        <div class="expense">
            <span>{e['title']}</span>
            <span>{e['category']}</span>
            <span>Rs {e['amount']}</span>

            <form action="/delete/{e['id']}?token={token}" method="post">
                <button class="delete">X</button>
            </form>
        </div>
        """

    html = f"""
    <html>
    <head>
        <title>Dashboard</title>
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

        <style>
            body {{
                font-family: Arial;
                margin:0;
                background:#eef2f7;
            }}
            .header {{
                background:#111827;
                color:white;
                padding:15px;
                text-align:center;
            }}
            .container {{
                display:grid;
                grid-template-columns:1fr 1fr 1fr;
                gap:15px;
                padding:15px;
            }}
            .card {{
                background:white;
                padding:15px;
                border-radius:12px;
                box-shadow:0 2px 8px rgba(0,0,0,0.1);
            }}
            .full {{
                grid-column: span 3;
            }}
            .big {{
                font-size:22px;
                color:#2563eb;
            }}
            input, select, button {{
                padding:8px;
                margin:5px 0;
                width:100%;
            }}
            button {{
                background:#2563eb;
                color:white;
                border:none;
                border-radius:6px;
            }}
            .delete {{
                background:red;
            }}
            .expense {{
                display:flex;
                justify-content:space-between;
                padding:8px;
                border-bottom:1px solid #eee;
            }}
            canvas {{
                max-width:220px;
                margin:auto;
            }}
            .warn {{
                color:red;
                font-weight:bold;
            }}
        </style>
    </head>

    <body>

        <div class="header">
            <h1>💰 Expense AI Dashboard</h1>
            <p>{user_email}</p>
        </div>

        <div class="container">

            <div class="card">
                <h3>Budget</h3>
                <div class="big">Rs {monthly_budget}</div>
            </div>

            <div class="card">
                <h3>Spent</h3>
                <div class="big">Rs {total}</div>
            </div>

            <div class="card">
                <h3>Remaining</h3>
                <div class="big {'warn' if remaining < 0 else ''}">Rs {remaining}</div>
            </div>

            <div class="card full">
                <h3>🔍 Search</h3>
                <form method="get">
                    <input name="search" placeholder="Food / Travel / Shopping">
                    <input type="hidden" name="token" value="{token}">
                    <button>Search</button>
                </form>
            </div>

            <div class="card">
                <h3>Add Expense</h3>
                <form action="/add?token={token}" method="post">
                    <input name="title" placeholder="Title">
                    <select name="category">
                        <option value="">Auto Detect</option>
                        <option>Food</option>
                        <option>Travel</option>
                        <option>Shopping</option>
                    </select>
                    <input name="amount" type="number">
                    <input name="expense_date" type="date" required>
                    <button>Add</button>
                </form>

                <form action="/delete-all?token={token}" method="post">
                    <button class="delete">Delete All</button>
                </form>
            </div>

            <div class="card">
                <h3>📊 Chart</h3>
                <canvas id="chart"></canvas>
            </div>

            <div class="card full">
                <h3>Expenses</h3>
                {expense_cards}
            </div>

            <div class="card full">
                <h3>🤖 AI Insights</h3>

                <p><b>Analysis:</b> {analysis}</p>
                <p><b>Savings:</b> {savings}</p>
                <p><b>Budget:</b> {budget}</p>

            </div>

        </div>

        <script>
            new Chart(document.getElementById('chart'), {{
                type: 'doughnut',
                data: {{
                    labels: {labels},
                    datasets: [{{ data: {values} }}]
                }}
            }});
        </script>

    </body>
    </html>
    """

    return HTMLResponse(html)


# =========================
# ➕ ADD (AUTO CATEGORY)
# =========================
@app.post("/add")
def add(request: Request, title: str = Form(...), category: str = Form(...), amount: float = Form(...), expense_date: str = Form(...)):

    token = request.query_params.get("token")

    if not token:
        return HTMLResponse("❌ Login required")

    user_email = decode_access_token(token)

    # 🔥 AUTO CATEGORY
    if not category:
        category = detect_category(title)

    add_expense(title, category, amount, expense_date, user_email)

    return RedirectResponse(url=f"/?token={token}", status_code=302)


# =========================
# ❌ DELETE ONE
# =========================
@app.post("/delete/{expense_id}")
def delete_one(expense_id: int, request: Request):

    token = request.query_params.get("token")
    user_email = decode_access_token(token)

    delete_expense_by_id(expense_id, user_email)

    return RedirectResponse(url=f"/?token={token}", status_code=302)


# =========================
# 🗑 DELETE ALL
# =========================
@app.post("/delete-all")
def delete_all(request: Request):

    token = request.query_params.get("token")
    user_email = decode_access_token(token)

    delete_all_expenses(user_email)

    return RedirectResponse(url=f"/?token={token}", status_code=302)