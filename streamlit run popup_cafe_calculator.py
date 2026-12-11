"""Pop-up cafe profit calculator.

Install: pip install streamlit pandas
Run:     streamlit run popup_cafe_calculator.py
All default prices are placeholders.
"""
import math

import pandas as pd
import streamlit as st

st.title("Pop-Up Cafe Calculator")

st.header("Per guest")
price = st.number_input("Ticket price (Rp)", min_value=0, value=100_000, step=5_000)
packaging = st.number_input("Cups, napkins, packaging (Rp)", min_value=0, value=8_000, step=1_000)

st.subheader("Menu in one ticket")
menu = st.data_editor(
    pd.DataFrame({
        "Item": ["Drink", "Savory", "Sweet"],
        "Ingredient cost (Rp)": [10_000, 17_000, 8_000],
    }),
    num_rows="dynamic",
)

st.header("Per session")
fixed = st.number_input("Fixed costs (Rp)", min_value=0, value=330_000, step=10_000)
guests = st.number_input("Expected guests", min_value=0, value=12, step=1)

ingredients = float(menu["Ingredient cost (Rp)"].fillna(0).sum())
margin = price - ingredients - packaging
profit = margin * guests - fixed
food_cost = ingredients / price if price else 0

st.header("Results")
col1, col2, col3 = st.columns(3)
col1.metric("Left per guest", f"Rp{margin:,.0f}")
col2.metric("Break-even guests", math.ceil(fixed / margin) if margin > 0 else "Never")
col3.metric("Session profit", f"Rp{profit:,.0f}")

st.write(f"Ingredient cost is {food_cost:.0%} of ticket price (target: 35% or less).")
if margin <= 0:
    st.error("You don't make money on each guest. Raise the price or cut costs.")
elif profit < 0:
    st.warning("This session loses money at this guest count.")
elif food_cost > 0.35:
    st.warning("Profitable, but ingredient cost is above target.")
else:
    st.success("Profitable and within your ingredient target.")
