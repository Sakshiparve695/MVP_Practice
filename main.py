from fastapi import FastAPI
import pandas as pd

app = FastAPI()

file_path = "data/developer_data.xlsx"

# Load sheets
jira_df = pd.read_excel(
    file_path,
    sheet_name="Fact_Jira_Issues"
)

pr_df = pd.read_excel(
    file_path,
    sheet_name="Fact_Pull_Requests"
)

deploy_df = pd.read_excel(
    file_path,
    sheet_name="Fact_CI_Deployments"
)

bug_df = pd.read_excel(
    file_path,
    sheet_name="Fact_Bug_Reports"
)


@app.get("/")
def home():
    return {
        "message": "Developer Productivity MVP Backend Running"
    }


@app.get("/developer-summary")
def developer_summary():

    # Cycle Time
    noah_tasks = jira_df[
        jira_df["developer_name"] == "Noah Patel"
    ]

    cycle_time = noah_tasks["cycle_time_days"].mean()

    # PR Throughput
    noah_prs = pr_df[
        pr_df["developer_name"] == "Noah Patel"
    ]

    pr_throughput = len(noah_prs)

    # Lead Time
    noah_deployments = deploy_df[
        deploy_df["developer_id"] == "DEV-002"
    ]

    lead_time = noah_deployments["lead_time_days"].mean()

    # Deployment Frequency
    deployment_frequency = len(noah_deployments)

    # Bug Rate
    noah_bugs = bug_df[
        bug_df["developer_id"] == "DEV-002"
    ]

    bug_rate = len(noah_bugs) / len(noah_tasks)

    return {
        "developer": "Noah Patel",
        "cycle_time": round(cycle_time, 2),
        "pr_throughput": pr_throughput,
        "lead_time": round(lead_time, 2),
        "deployment_frequency": deployment_frequency,
        "bug_rate": round(bug_rate, 2)
    }