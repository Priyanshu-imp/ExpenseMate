
import streamlit as st
import pandas as pd
import plotly.express as px
from database import create_tables, add_expense, get_expenses
from datetime import date
from database import (
    update_expense,
    delete_expense
)

st.set_page_config(
    page_title="ExpenseMate",
    page_icon="💰",
    layout="wide"
)

create_tables()

st.title("💰 ExpenseMate")
st.write("Manage your daily expenses")

st.divider()

st.header("Add New Expense")

with st.form("expense_form"):

    title = st.text_input("Expense Name")

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.01,
        step=10.0
    )

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Bills",
         "Entertainment", "Health", "Other"]
    )

    payment_method = st.selectbox(
        "Payment Method",
        ["Cash", "UPI", "Debit Card",
         "Credit Card", "Net Banking"]
    )

    expense_date = st.date_input(
        "Expense Date",
        value=date.today()
    )

    submitted = st.form_submit_button("Add Expense")

    if submitted:

        if title.strip() == "":
            st.error("Please enter expense name")

        else:
            add_expense(
                title.strip(),
                amount,
                category,
                payment_method,
                expense_date.isoformat()
            )

            st.success("Expense added successfully!")


st.divider()

st.header("Expense History")

expenses = get_expenses()

if expenses:

    import pandas as pd

    df = pd.DataFrame(
        expenses,
        columns=[
            "ID",
            "Title",
            "Amount",
            "Category",
            "Payment Method",
            "Date"
        ]
    )

    total_expense = df["Amount"].sum()

    st.metric(
        "Total Expenses",
        f"₹{total_expense:,.2f}"
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No expenses added yet.")


st.divider()

st.header("✏️ Edit Expense")

expenses = get_expenses()

if expenses:

    selected_expense = st.selectbox(
        "Select expense to edit",
        options=expenses,
        format_func=lambda x: f"#{x[0]} - {x[1]} (₹{x[2]})",
        key="edit_expense_select"
    )

    with st.form("edit_expense_form"):

        new_title = st.text_input(
            "Expense Name",
            value=selected_expense[1]
        )

        new_amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            value=float(selected_expense[2]),
            step=10.0
        )

        categories = [
            "Food", "Travel", "Shopping", "Bills",
            "Entertainment", "Health", "Other"
        ]

        category_index = categories.index(selected_expense[3])

        new_category = st.selectbox(
            "Category",
            categories,
            index=category_index
        )

        methods = [
            "Cash", "UPI", "Debit Card",
            "Credit Card", "Net Banking"
        ]

        method_index = methods.index(selected_expense[4])

        new_payment = st.selectbox(
            "Payment Method",
            methods,
            index=method_index
        )

        new_date = st.date_input(
            "Expense Date",
            value=date.fromisoformat(selected_expense[5])
        )

        update_button = st.form_submit_button("Update Expense")

        if update_button:

            if new_title.strip() == "":
                st.error("Expense name cannot be empty")

            else:
                update_expense(
                    selected_expense[0],
                    new_title.strip(),
                    new_amount,
                    new_category,
                    new_payment,
                    new_date.isoformat()
                )

                st.success("Expense updated successfully!")
                st.rerun()

else:
    st.info("No expenses available to edit.")


st.divider()

st.header("🗑️ Delete Expense")

expenses = get_expenses()

if expenses:

    expense_to_delete = st.selectbox(
        "Select expense to delete",
        options=expenses,
        format_func=lambda x: f"#{x[0]} - {x[1]} (₹{x[2]})",
        key="delete_expense_select"
    )

    confirm_delete = st.checkbox(
        "I confirm that I want to delete this expense"
    )

    if st.button("Delete Expense", type="primary"):

        if confirm_delete:

            delete_expense(expense_to_delete[0])

            st.success("Expense deleted successfully!")

            st.rerun()

        else:
            st.warning("Please confirm before deleting.")

else:
    st.info("No expenses available to delete.")


# ==============================
# EXPENSE ANALYTICS DASHBOARD
# ==============================

st.divider()
st.header("📊 Expense Analytics")

expenses = get_expenses()

if expenses:

    df = pd.DataFrame(
        expenses,
        columns=[
            "ID", "Title", "Amount",
            "Category", "Payment Method", "Date"
        ]
    )

    df["Date"] = pd.to_datetime(df["Date"])

    # SEARCH
    st.subheader("Search Expenses")

    search_query = st.text_input("Search expense name")

    # FILTERS
    st.subheader("Filter Expenses")

    col1, col2 = st.columns(2)

    with col1:
        categories = st.multiselect(
            "Category",
            df["Category"].unique()
        )

    with col2:
        methods = st.multiselect(
            "Payment Method",
            df["Payment Method"].unique()
        )

    filtered_df = df.copy()

    if search_query:
        filtered_df = filtered_df[
            filtered_df["Title"].str.contains(
                search_query,
                case=False,
                na=False,
                regex=False
            )
        ]

    if categories:
        filtered_df = filtered_df[
            filtered_df["Category"].isin(categories)
        ]

    if methods:
        filtered_df = filtered_df[
            filtered_df["Payment Method"].isin(methods)
        ]

    # DATE FILTER
    st.subheader("Date Range")

    col1, col2 = st.columns(2)

    min_date = df["Date"].min().date()
    max_date = df["Date"].max().date()

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=min_date,
            min_value=min_date,
            max_value=max_date,
            key="start_date"
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=max_date,
            min_value=min_date,
            max_value=max_date,
            key="end_date"
        )

    if start_date > end_date:
        st.error("Invalid date range.")

    else:

        filtered_df = filtered_df[
            (filtered_df["Date"].dt.date >= start_date) &
            (filtered_df["Date"].dt.date <= end_date)
        ]

        # FILTERED RECORDS
        st.subheader("Expense Records")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        # KEY METRICS
        st.subheader("Spending Overview")

        total = filtered_df["Amount"].sum()
        count = len(filtered_df)

        average = (
            filtered_df["Amount"].mean()
            if count > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Spending", f"₹{total:,.2f}")
        col2.metric("Transactions", count)
        col3.metric("Average Expense", f"₹{average:,.2f}")

        if not filtered_df.empty:

            # CATEGORY CHART
            st.subheader("Category-wise Spending")

            category_data = filtered_df.groupby(
                "Category"
            )["Amount"].sum().reset_index()

            fig1 = px.pie(
                category_data,
                names="Category",
                values="Amount",
                hole=0.4
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

            # MONTHLY CHART
            st.subheader("Monthly Spending")

            monthly_data = filtered_df.copy()

            monthly_data["Month"] = (
                monthly_data["Date"]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_data = monthly_data.groupby(
                "Month"
            )["Amount"].sum().reset_index()

            fig2 = px.bar(
                monthly_data,
                x="Month",
                y="Amount",
                title="Monthly Expense Trend"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        else:
            st.info("No expenses found for selected filters.")

else:
    st.info("Add expenses to see analytics.")

