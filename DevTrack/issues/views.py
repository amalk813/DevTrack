from issues.models import LowPriorityIssue
from issues.models import CriticalIssue
import os
import json
from typing import List

from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from issues.models import Reporter, Issue

REPORTER_FILE = os.path.join(os.path.dirname(__file__), "data", "reporters.json")
ISSUE_FILE = os.path.join(os.path.dirname(__file__), "data", "issues.json")

@api_view(['POST','GET'])
def reporter_detail(request: Request):
    if request.method == 'POST':
        data = request.data
        reporter = Reporter(
            id=data.get('id'),
            name=data.get('name'),
            email=data.get('email'),
            team=data.get('team')
        )
        try:
            reporter.validate()
            if reporter_id_exists(reporter.id):
                return Response({"error": "Reporter id already in use"}, status=400)
            create_reporter_in_file(reporter)
            return Response(reporter.__dict__, status=201)
        except ValueError as e:
            return Response({"error": str(e)}, status=400)
    
    elif request.method == 'GET':
        reporters = read_tasks_from_file(REPORTER_FILE)
        id_query_param = request.GET.get("id")
        if id_query_param:
            for reporter in reporters:
                if str(reporter.get("id")) == id_query_param:
                    return Response(reporter, status=200)
            return Response({"error": "Reporter not found"}, status=404)
        else:
            return Response(reporters, status=200)
    else:
        return Response({"message":"Method not defined"})

@api_view(['POST','GET'])
def issue_detail(request: Request):
    if request.method == 'POST':
        data = request.data
        if data.get("priority") == "critical":
            issue_class = CriticalIssue
        elif data.get("priority") == "low":
            issue_class = LowPriorityIssue
        else:
            issue_class = Issue
        
        issue = issue_class(
            id=data.get('id'),
            title=data.get('title'),
            description=data.get('description'),
            status=data.get('status'),
            priority=data.get('priority'),
            reporter_id=data.get('reporter_id')
        )
        try:
            issue.validate()
            if issue_id_exists(issue.id):
                return Response({"error": "Issue id already in use"}, status=400)
            if not reporter_id_exists(issue.reporter_id):
                return Response({"error": "Reporter does not exist"}, status=400)
            if isinstance(issue, CriticalIssue):
                issue.message = issue.describe()
            if isinstance(issue, LowPriorityIssue):
                issue.message = issue.describe()
            create_issue_in_file(issue)
            response_data = issue.__dict__
            return Response(response_data, status=201)
        except ValueError as e:
            return Response({"error": str(e)}, status=400)
    
    elif request.method == 'GET':
        issues = read_tasks_from_file(ISSUE_FILE)
        id_query_param = request.GET.get("id")
        status_query_param = request.GET.get("status")
        if id_query_param:
            for issue in issues:
                if str(issue.get("id")) == id_query_param:
                    return Response(issue, status=200)
            return Response({"error": "Issue not found"}, status=404)
        elif status_query_param:
            matched_issues = [issue for issue in issues if str(issue.get("status")) == status_query_param]
            if matched_issues:
                return Response(matched_issues, status=200)
            return Response({"error": "No issues found with this status"}, status=404)
        else:
            return Response(issues, status=200)
    else:
        return Response({"message":"Method not defined"})

#Controller Functions
def create_reporter_in_file(reporter: Reporter) -> None:
    reporters = read_tasks_from_file(REPORTER_FILE)
    reporters.append(reporter.__dict__)
    write_tasks_to_file(REPORTER_FILE, reporters)

def reporter_id_exists(reporter_id: int) -> bool:
    reporters = read_tasks_from_file(REPORTER_FILE)
    return any(existing.get("id") == reporter_id for existing in reporters)

def create_issue_in_file(issue: Issue) -> None:
    issues = read_tasks_from_file(ISSUE_FILE)
    issues.append(issue.__dict__)
    write_tasks_to_file(ISSUE_FILE, issues)

def issue_id_exists(issue_id: int) -> bool:
    issues = read_tasks_from_file(ISSUE_FILE)
    return any(existing.get("id") == issue_id for existing in issues)


##Supporting funcitons
def read_tasks_from_file(file_path) -> List[dict]:
    if not os.path.exists(file_path):
        return []
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
        return json.loads(content) if content.strip() else []

def write_tasks_to_file(file_path, tasks: List[dict]) -> None:
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(json.dumps(tasks, default=str, indent=2))