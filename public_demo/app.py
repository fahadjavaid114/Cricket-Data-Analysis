"""Streamlit browser version of the original exploratory notebook (synthetic only)."""
import pandas as pd
import streamlit as st

from analysis import (
    GROUNDS,
    SEASONS,
    TEAMS,
    batting_summaries,
    filter_matches,
    match_summaries,
    run_pivot,
    sample_data,
)

st.set_page_config(page_title="Cricket Data Analysis", page_icon="🏏", layout="wide")
st.title("🏏 Cricket Data Analysis")
st.caption("Fahad Javaid · Exploratory data analysis · pandas and Streamlit")
st.warning(
    "Fictional sample data only. Teams, players, grounds, dates, scores and future-season "
    "identifiers are invented for this educational demo. They are not historical cricket or "
    "Pakistan Super League results."
)
st.markdown(
    "Explore the grouping, filtering, visualizations and pivot-table operations from the "
    "original cricket analysis notebook. No predictions or real-world statistics are claimed."
)

batting, matches, deliveries = sample_data()
metric_a, metric_b, metric_c = st.columns(3)
metric_a.metric("Sample batting rows", len(batting))
metric_b.metric("Sample matches", len(matches))
metric_c.metric("Sample deliveries", len(deliveries))

st.sidebar.header("Explore")
section = st.sidebar.radio(
    "Analysis section", ["Match results", "Batting records", "Season / match pivot", "Data inspection"]
)

if section == "Match results":
    st.header("Match results")
    grounds = st.multiselect("Grounds", list(GROUNDS), default=list(GROUNDS))
    teams = st.multiselect("Teams playing", list(TEAMS), default=list(TEAMS))
    selected = filter_matches(matches, grounds, teams)
    st.metric("Matching fictional matches", len(selected))
    if selected.empty:
        st.info("No matching fictional matches. Select a ground and a playing team.")
    else:
        winners, appearances = match_summaries(selected)
        col_a, col_b = st.columns(2)
        with col_a:
            st.subheader("Wins by team")
            st.bar_chart(winners)
            st.dataframe(winners)
        with col_b:
            st.subheader("Appearances by team (both sides)")
            st.bar_chart(appearances)
            st.dataframe(appearances)
        st.caption("Appearances count both sides of every selected match; wins count recorded winners only.")
        st.subheader("Sample match records")
        st.dataframe(
            selected.sort_values(["Ground", "Winner"], ascending=[False, True]).reset_index(drop=True),
            hide_index=True,
        )

elif section == "Batting records":
    st.header("Batting records")
    teams = st.multiselect("Batting teams", list(TEAMS), default=list(TEAMS))
    selected = batting[batting["Team"].isin(teams)]
    st.metric("Matching fictional innings", len(selected))
    if selected.empty:
        st.info("Select at least one batting team to view the sample data.")
    else:
        team_summary, player_summary = batting_summaries(selected)
        left, right = st.columns(2)
        with left:
            st.subheader("Total runs by team")
            st.bar_chart(team_summary[["Runs"]])
            st.dataframe(team_summary)
        with right:
            st.subheader("Total sixes by player")
            st.bar_chart(player_summary[["Sixes"]])
            st.dataframe(player_summary)
        st.subheader("Sample batting records")
        st.dataframe(selected.reset_index(drop=True), hide_index=True)

elif section == "Season / match pivot":
    st.header("Season / match pivot")
    st.caption(
        "As in the notebook's PSL pivot, match number is the row, season is the column, "
        "and delivery runs are summed. Each fictional match has only twelve sample deliveries."
    )
    seasons = st.multiselect("Fictional seasons", list(SEASONS), default=list(SEASONS))
    numbers = st.multiselect("Match numbers", list(range(1, 7)), default=list(range(1, 7)))
    selected = deliveries[deliveries["psl_year"].isin(seasons) & deliveries["match_number"].isin(numbers)]
    st.metric("Sample deliveries selected", len(selected))
    if selected.empty:
        st.info("Select at least one season and one match number.")
    else:
        pivot = run_pivot(selected)
        pivot.columns = pivot.columns.astype(str)
        st.subheader("Summed sample runs")
        st.dataframe(pivot)
        st.line_chart(pivot)
        st.caption("Values are sums over the supplied example deliveries, not actual match totals.")

else:
    st.header("Data inspection")
    dataset = st.selectbox("Sample dataset", ["Batting records", "Match results", "Delivery samples"])
    selected = {
        "Batting records": batting, "Match results": matches, "Delivery samples": deliveries
    }[dataset]
    st.write(f"Shape: **{selected.shape[0]} rows × {selected.shape[1]} columns**")
    st.dataframe(
        pd.DataFrame({"Column": selected.columns, "Data type": selected.dtypes.astype(str).values}),
        hide_index=True,
    )
    st.subheader("First seven rows")
    st.dataframe(selected.head(7), hide_index=True)
    st.subheader("Last seven rows")
    st.dataframe(selected.tail(7), hide_index=True)

st.divider()
st.caption(
    "No uploaded files or outside data sources are used. The original Jupyter notebook and its "
    "licensed-input instructions are preserved in the repository."
)
