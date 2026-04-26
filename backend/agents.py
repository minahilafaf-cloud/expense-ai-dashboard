# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# llm = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.3-70b-versatile"
# )


# def run_agents(expenses):

#     data_text = "\n".join(
#         [f"{e['title']} - {e['category']} - Rs {e['amount']}" for e in expenses]
#     )

#     # 🧠 Agent 1: Analysis
#     analysis_prompt = f"""
# Tum Expense Analysis Agent ho.

# Yeh expense data hai:
# {data_text}

# Roman Urdu mein batao:
# - sab se zyada paisa kahan lag raha hai
# - overall spending kaisi hai
# """

#     # 💰 Agent 2: Savings
#     savings_prompt = f"""
# Tum Savings Advisor ho.

# Expense data:
# {data_text}

# Roman Urdu mein batao:
# - kahan paisa bacha sakte hain
# - unnecessary expenses kaun se hain
# - 3 saving tips do
# """

#     # 📊 Agent 3: Budget
#     budget_prompt = f"""
# Tum Budget Planner ho.

# Expense data:
# {data_text}

# Roman Urdu mein next month ka budget plan banao.
# """

#     analysis = llm.invoke(analysis_prompt).content
#     savings = llm.invoke(savings_prompt).content
#     budget = llm.invoke(budget_prompt).content

#     return {
#         "analysis": analysis,
#         "savings": savings,
#         "budget": budget
#     }











# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# # Load .env file
# load_dotenv()

# # ✅ Safe model (latest stable)
# llm = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.1-8b-instant"
# )


# def safe_llm_call(prompt: str) -> str:
#     """
#     Safe wrapper so app crash na ho agar API fail ho jaye
#     """
#     try:
#         response = llm.invoke(prompt)

#         # LangChain AIMessage safe handling
#         if hasattr(response, "content"):
#             return response.content
#         return str(response)

#     except Exception as e:
#         return f"AI Error: {str(e)}"


# def run_agents(expenses):
#     # Convert DB data into readable text
#     data_text = "\n".join(
#         [f"{e['title']} - {e['category']} - Rs {e['amount']}" for e in expenses]
#     )

#     # ---------------------------
#     # 1. EXPENSE ANALYSIS AGENT
#     # ---------------------------
#     analysis_prompt = f"""
# Tum aik Expense Analysis Agent ho.

# Expense data:
# {data_text}

# Roman Urdu mein simple analysis do:
# - sab se zyada paisa kis category par ja raha hai
# - overall spending ka summary
# """

#     # ---------------------------
#     # 2. SAVINGS AGENT
#     # ---------------------------
#     savings_prompt = f"""
# Tum aik Savings Suggestion Agent ho.

# Expense data:
# {data_text}

# Roman Urdu mein batao:
# - kin expenses ko kam kiya ja sakta hai
# - 3 practical saving tips do
# """

#     # ---------------------------
#     # 3. BUDGET AGENT
#     # ---------------------------
#     budget_prompt = f"""
# Tum aik Budget Planning Agent ho.

# Expense data:
# {data_text}

# Roman Urdu mein next month ka simple budget plan do:
# - category wise budget suggest karo
# """

#     # Run all agents safely
#     analysis = safe_llm_call(analysis_prompt)
#     savings = safe_llm_call(savings_prompt)
#     budget = safe_llm_call(budget_prompt)

#     return {
#         "analysis": analysis,
#         "savings": savings,
#         "budget": budget
#     }









# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# # Load env
# load_dotenv()

# # 🔥 LLM
# llm = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.1-8b-instant"
# )


# # =========================
# # 🔐 SAFE CALL
# # =========================
# def safe_llm_call(prompt: str) -> str:
#     try:
#         response = llm.invoke(prompt)

#         if hasattr(response, "content"):
#             return response.content.strip()

#         return str(response)

#     except Exception as e:
#         return f"AI Error: {str(e)}"


# # =========================
# # 🤖 MAIN AGENTS
# # =========================
# def run_agents(expenses):

#     # Convert to readable text
#     data_text = "\n".join(
#         [f"{e['title']} | {e['category']} | Rs {e['amount']}" for e in expenses]
#     )

#     if not data_text:
#         return {
#             "analysis": "No data available.",
#             "savings": "No data available.",
#             "budget": "No data available."
#         }

#     # ---------------------------
#     # 🧠 1. ANALYSIS AGENT
#     # ---------------------------
#     analysis_prompt = f"""
# You are a professional Financial Analyst AI.

# Analyze the following expense data and provide a clear, structured response.

# Requirements:
# - Respond ONLY in English
# - Keep it short and professional
# - Use bullet points
# - No emojis

# Tasks:
# 1. Identify which category has the highest spending
# 2. Give a short summary of overall spending behavior

# Expense Data:
# {data_text}
# """

#     # ---------------------------
#     # 💡 2. SAVINGS AGENT
#     # ---------------------------
#     savings_prompt = f"""
# You are a smart Savings Advisor AI.

# Based on the expense data below, provide practical and realistic saving tips.

# Requirements:
# - Respond ONLY in English
# - Use bullet points
# - Give exactly 3 actionable tips
# - Keep it simple and practical

# Expense Data:
# {data_text}
# """

#     # ---------------------------
#     # 📊 3. BUDGET AGENT
#     # ---------------------------
#     budget_prompt = f"""
# You are a Budget Planning AI.

# Create a simple and realistic monthly budget plan based on the expenses.

# Requirements:
# - Respond ONLY in English
# - Suggest category-wise budget (Food, Travel, Shopping)
# - Keep it short and structured
# - Use bullet points

# Expense Data:
# {data_text}
# """

#     # 🔥 Run agents
#     analysis = safe_llm_call(analysis_prompt)
#     savings = safe_llm_call(savings_prompt)
#     budget = safe_llm_call(budget_prompt)

#     return {
#         "analysis": analysis,
#         "savings": savings,
#         "budget": budget
#     }



# # upgrade code
# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# llm = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.1-8b-instant"
# )


# def safe_llm_call(prompt: str) -> str:
#     try:
#         response = llm.invoke(prompt)
#         return response.content if hasattr(response, "content") else str(response)
#     except Exception as e:
#         return f"AI Error: {str(e)}"


# # =========================
# # 🔥 AUTO CATEGORY AGENT
# # =========================
# def detect_category(title: str) -> str:
#     prompt = f"""
# You are an intelligent expense classifier.

# Classify the expense into ONE category:
# Food, Travel, Shopping

# Expense: {title}

# Rules:
# - Pizza, burger, restaurant → Food
# - Uber, bus, fuel → Travel
# - Clothes, shoes, electronics → Shopping

# Only return category name.
# """

#     result = safe_llm_call(prompt).strip()

#     allowed = ["Food", "Travel", "Shopping"]

#     for cat in allowed:
#         if cat.lower() in result.lower():
#             return cat

#     return "Shopping"


# # =========================
# # 🤖 AGENTIC ANALYSIS SYSTEM
# # =========================
# def run_agents(expenses):

#     if not expenses:
#         return {
#             "analysis": "No expenses yet.",
#             "savings": "Start tracking to get insights.",
#             "budget": "No data available."
#         }

#     total = sum(e["amount"] for e in expenses)

#     food = sum(e["amount"] for e in expenses if e["category"] == "Food")
#     travel = sum(e["amount"] for e in expenses if e["category"] == "Travel")
#     shopping = sum(e["amount"] for e in expenses if e["category"] == "Shopping")

#     # 🔥 DECISION LOGIC (REAL AGENT)
#     insights = []

#     if total > 10000:
#         insights.append("Your overall monthly spending is high.")

#     if food > travel and food > shopping:
#         insights.append("Food is your highest spending category.")

#     if shopping > 3000:
#         insights.append("You are overspending on shopping.")

#     if travel < 1000:
#         insights.append("Travel expenses are minimal.")

#     # 🔥 AI EXPLANATION
#     prompt = f"""
# You are a professional financial data analyst.

# Based on these insights:
# {insights}

# Explain clearly:
# - Spending pattern
# - Key problems
# - Short recommendation

# Keep it short and professional in English.
# """

#     analysis = safe_llm_call(prompt)

#     # 🔥 Savings Agent
#     savings_prompt = f"""
# Give 3 practical money-saving tips based on:
# Total = {total}, Food = {food}, Shopping = {shopping}

# Keep it short and actionable.
# """
#     savings = safe_llm_call(savings_prompt)

#     # 🔥 Budget Agent
#     budget = f"""
# Recommended Monthly Budget:
# Food: Rs {int(total * 0.4)}
# Travel: Rs {int(total * 0.2)}
# Shopping: Rs {int(total * 0.3)}
# Savings: Rs {int(total * 0.1)}
# """

#     return {
#         "analysis": analysis,
#         "savings": savings,
#         "budget": budget
#     }






# upgrade code
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant"
)


def safe_llm_call(prompt: str) -> str:
    try:
        response = llm.invoke(prompt)
        return response.content if hasattr(response, "content") else str(response)
    except Exception as e:
        return f"AI Error: {str(e)}"


# =========================
# 🔥 AUTO CATEGORY AGENT (IMPROVED)
# =========================
def detect_category(title: str) -> str:
    prompt = f"""
You are an intelligent expense classifier.

Classify the expense into ONE category:
Food, Travel, Shopping

Expense: {title}

Rules:
- Pizza, burger, restaurant → Food
- Uber, bus, fuel → Travel
- Clothes, shoes, electronics → Shopping

Return ONLY one word: Food / Travel / Shopping
"""

    result = safe_llm_call(prompt).strip()

    allowed = ["Food", "Travel", "Shopping"]

    for cat in allowed:
        if cat.lower() in result.lower():
            return cat

    return "Shopping"


# =========================
# 🔮 PREDICTION AGENT (NEW)
# =========================
def predict_spending(expenses):

    if not expenses:
        return "Not enough data for prediction."

    total = sum(e["amount"] for e in expenses)

    data_text = "\n".join(
        [f"{e['title']} - Rs {e['amount']}" for e in expenses]
    )

    prompt = f"""
You are a financial prediction AI.

User past expenses:
{data_text}

Total spending: Rs {total}

Predict next month's total expense.

Give ONE short answer only.
"""

    return safe_llm_call(prompt)


# =========================
# 🤖 AGENTIC ANALYSIS SYSTEM (UPGRADED)
# =========================
def run_agents(expenses):

    if not expenses:
        return {
            "analysis": "No expenses yet.",
            "savings": "Start tracking to get insights.",
            "budget": "No data available.",
            "prediction": "No data"
        }

    total = sum(e["amount"] for e in expenses)

    food = sum(e["amount"] for e in expenses if e["category"] == "Food")
    travel = sum(e["amount"] for e in expenses if e["category"] == "Travel")
    shopping = sum(e["amount"] for e in expenses if e["category"] == "Shopping")

    # =========================
    # 🔥 SMART DECISION ENGINE (AGENTIC LOGIC)
    # =========================
    insights = []

    if total > 10000:
        insights.append("High overall spending detected.")

    if food > travel and food > shopping:
        insights.append("Food is the highest expense category.")

    if shopping > 3000:
        insights.append("Shopping expenses are too high.")

    if travel < 1000:
        insights.append("Travel spending is low.")

    if total < 2000:
        insights.append("Overall spending is very low.")

    # =========================
    # 🤖 PROFESSIONAL AI ANALYSIS
    # =========================
    analysis_prompt = f"""
You are a professional financial analyst.

Based on these insights:
{insights}

And data:
Total={total}, Food={food}, Travel={travel}, Shopping={shopping}

Explain clearly:
1. Spending pattern
2. Key problem
3. Smart recommendation

Keep it short, professional, and in English.
"""

    analysis = safe_llm_call(analysis_prompt)

    # =========================
    # 💰 SAVINGS AGENT (IMPROVED)
    # =========================
    savings_prompt = f"""
You are a savings expert.

Based on:
Total={total}, Food={food}, Shopping={shopping}

Give 3 practical and realistic saving tips.

Keep it short and clear.
"""

    savings = safe_llm_call(savings_prompt)

    # =========================
    # 📊 BUDGET AGENT (SMART)
    # =========================
    budget = f"""
Recommended Monthly Budget:
Food: Rs {int(total * 0.4)}
Travel: Rs {int(total * 0.2)}
Shopping: Rs {int(total * 0.3)}
Savings: Rs {int(total * 0.1)}
"""

    # =========================
    # 🔮 PREDICTION CALL
    # =========================
    prediction = predict_spending(expenses)

    return {
        "analysis": analysis,
        "savings": savings,
        "budget": budget,
        "prediction": prediction
    }