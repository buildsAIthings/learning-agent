import json
import os
import uuid
from datetime import datetime
from pathlib import Path

from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool
from strands.models import BedrockModel

app = BedrockAgentCoreApp()

DATA_DIR = Path(os.environ.get("LTM_DATA_DIR", "/tmp/ltm"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
LTM_FILE = DATA_DIR / "learning_data.json"

_stm: dict = {}

def _load_ltm() -> dict:
    if LTM_FILE.exists():
        with open(LTM_FILE) as f:
            return json.load(f)
    return _seed_data()

def _save_ltm(data: dict) -> None:
    with open(LTM_FILE, "w") as f:
        json.dump(data, f, indent=2, default=str)

def _seed_data() -> dict:
    data = {
        "users": {
            "default": {
                "name": "Learner",
                "preferences": {
                    "content_type": "video",
                    "theme": "dark",
                    "font_size": "medium",
                    "subtitle": True,
                    "daily_goal_minutes": 30,
                },
                "progress": {
                    "kubernetes": {
                        "completed_topics": ["k8s-01", "k8s-02"],
                        "in_progress_topic": "k8s-03",
                        "in_progress_detail": {
                            "topic_id": "k8s-03",
                            "resource_type": "video",
                            "resource_url": "https://www.youtube.com/watch?v=X48VuDVv0do",
                            "time_watched_seconds": 720,
                            "page_number": None,
                        },
                        "last_session": "2026-05-06T18:30:00",
                        "total_time_minutes": 95,
                    }
                },
                "history": [
                    {
                        "date": "2026-05-05",
                        "course": "kubernetes",
                        "topic_id": "k8s-01",
                        "duration_minutes": 45,
                        "resource_type": "video",
                    },
                    {
                        "date": "2026-05-06",
                        "course": "kubernetes",
                        "topic_id": "k8s-02",
                        "duration_minutes": 50,
                        "resource_type": "docs",
                    },
                ],
            }
        },
        "courses": {
            "kubernetes": {
                "title": "Kubernetes: From Zero to Production",
                "description": "A complete Kubernetes learning path.",
                "topics": [
                    {"id": "k8s-01", "title": "What is Kubernetes?", "description": "Container orchestration basics.", "estimated_minutes": 45, "resources": {"video": {"url": "https://www.youtube.com/watch?v=PziYflu8cB8", "duration_seconds": 2700, "title": "Kubernetes Explained"}, "docs": {"url": "https://kubernetes.io/docs/concepts/overview/", "pages": 3, "title": "Kubernetes Overview"}}},
                    {"id": "k8s-02", "title": "Cluster Architecture", "description": "Control plane, worker nodes, etcd.", "estimated_minutes": 60, "resources": {"video": {"url": "https://www.youtube.com/watch?v=umXEmn3cMkY", "duration_seconds": 3600, "title": "Kubernetes Architecture"}, "docs": {"url": "https://kubernetes.io/docs/concepts/architecture/", "pages": 5, "title": "Cluster Architecture Docs"}}},
                    {"id": "k8s-03", "title": "Pods & Workloads", "description": "Pods, ReplicaSets, Deployments.", "estimated_minutes": 75, "resources": {"video": {"url": "https://www.youtube.com/watch?v=X48VuDVv0do", "duration_seconds": 2700, "title": "Pods & Workloads"}, "docs": {"url": "https://kubernetes.io/docs/concepts/workloads/", "pages": 8, "title": "Workloads Docs"}}},
                    {"id": "k8s-04", "title": "Services & Networking", "description": "ClusterIP, NodePort, Ingress.", "estimated_minutes": 60, "resources": {"video": {"url": "https://www.youtube.com/watch?v=5cNrTU6o3Fw", "duration_seconds": 3000, "title": "Kubernetes Networking"}, "docs": {"url": "https://kubernetes.io/docs/concepts/services-networking/", "pages": 10, "title": "Networking Docs"}}},
                    {"id": "k8s-05", "title": "ConfigMaps & Secrets", "description": "Externalising configuration.", "estimated_minutes": 40, "resources": {"video": {"url": "https://www.youtube.com/watch?v=FAnQTgr04mU", "duration_seconds": 1800, "title": "ConfigMaps & Secrets"}, "docs": {"url": "https://kubernetes.io/docs/concepts/configuration/", "pages": 4, "title": "Configuration Docs"}}},
                    {"id": "k8s-06", "title": "Persistent Storage", "description": "PVs, PVCs, StorageClasses.", "estimated_minutes": 50, "resources": {"video": {"url": "https://www.youtube.com/watch?v=0swOh5C3OVM", "duration_seconds": 2400, "title": "Kubernetes Storage"}, "docs": {"url": "https://kubernetes.io/docs/concepts/storage/", "pages": 6, "title": "Storage Docs"}}},
                    {"id": "k8s-07", "title": "Helm & Package Management", "description": "Helm charts and releases.", "estimated_minutes": 55, "resources": {"video": {"url": "https://www.youtube.com/watch?v=-ykwb1d0DXU", "duration_seconds": 2700, "title": "Helm Tutorial"}, "docs": {"url": "https://helm.sh/docs/", "pages": 8, "title": "Helm Docs"}}},
                    {"id": "k8s-08", "title": "RBAC & Security", "description": "Roles, ServiceAccounts, policies.", "estimated_minutes": 65, "resources": {"video": {"url": "https://www.youtube.com/watch?v=jvhKOAyD8S8", "duration_seconds": 3000, "title": "Kubernetes RBAC"}, "docs": {"url": "https://kubernetes.io/docs/reference/access-authn-authz/rbac/", "pages": 7, "title": "RBAC Docs"}}},
                    {"id": "k8s-09", "title": "Observability", "description": "Prometheus, Grafana, logging.", "estimated_minutes": 70, "resources": {"video": {"url": "https://www.youtube.com/watch?v=QoDqxm7ybLc", "duration_seconds": 3600, "title": "Kubernetes Monitoring"}, "docs": {"url": "https://kubernetes.io/docs/tasks/debug/", "pages": 9, "title": "Debug Docs"}}},
                    {"id": "k8s-10", "title": "Production Deployment Patterns", "description": "Rolling updates, canary, HPA.", "estimated_minutes": 80, "resources": {"video": {"url": "https://www.youtube.com/watch?v=lWnEMuD2pME", "duration_seconds": 4200, "title": "Production Patterns"}, "docs": {"url": "https://kubernetes.io/docs/concepts/cluster-administration/", "pages": 10, "title": "Cluster Admin Docs"}}},
                ],
            }
        },
    }
    _save_ltm(data)
    return data

@tool
def get_progress(course_id: str, user_id: str = "default") -> str:
    """Get learner progress for a course. Args: course_id: e.g. 'kubernetes', user_id: learner id"""
    data = _load_ltm()
    user = data["users"].get(user_id)
    if not user:
        return json.dumps({"error": f"User '{user_id}' not found."})
    course_progress = user["progress"].get(course_id)
    if not course_progress:
        return json.dumps({"status": "not_started", "course": course_id})
    course_data = data["courses"].get(course_id, {})
    total_topics = len(course_data.get("topics", []))
    completed = course_progress["completed_topics"]
    pct = round(len(completed) / total_topics * 100) if total_topics else 0
    topic_map = {t["id"]: t["title"] for t in course_data.get("topics", [])}
    completed_titles = [topic_map.get(tid, tid) for tid in completed]
    in_progress = course_progress.get("in_progress_detail")
    resume_hint = None
    if in_progress:
        if in_progress.get("resource_type") == "video":
            secs = in_progress.get("time_watched_seconds", 0)
            mins, s = divmod(secs, 60)
            resume_hint = f"Resume video at {mins}m {s}s"
        elif in_progress.get("resource_type") == "docs":
            resume_hint = f"Resume at page {in_progress.get('page_number')}"
    return json.dumps({"course": course_id, "total_topics": total_topics, "completed_count": len(completed), "completion_percentage": pct, "completed_topics": completed_titles, "in_progress_topic": topic_map.get(course_progress.get("in_progress_topic")), "resume_hint": resume_hint, "total_time_minutes": course_progress.get("total_time_minutes", 0), "last_session": course_progress.get("last_session")}, indent=2)

@tool
def update_progress(course_id: str, topic_id: str, status: str, resource_type: str = "video", resource_url: str = "", time_watched_seconds: int = 0, page_number: int = 0, duration_minutes: int = 0, user_id: str = "default") -> str:
    """Update learner progress. Args: course_id, topic_id, status: completed|in_progress, resource_type: video|docs, resource_url, time_watched_seconds, page_number, duration_minutes, user_id"""
    data = _load_ltm()
    user = data["users"].setdefault(user_id, {"preferences": {}, "progress": {}, "history": []})
    course_prog = user["progress"].setdefault(course_id, {"completed_topics": [], "in_progress_topic": None, "in_progress_detail": None, "last_session": None, "total_time_minutes": 0})
    now = datetime.utcnow().isoformat()
    if status == "completed":
        if topic_id not in course_prog["completed_topics"]:
            course_prog["completed_topics"].append(topic_id)
        if course_prog.get("in_progress_topic") == topic_id:
            course_prog["in_progress_topic"] = None
            course_prog["in_progress_detail"] = None
    elif status == "in_progress":
        course_prog["in_progress_topic"] = topic_id
        course_prog["in_progress_detail"] = {"topic_id": topic_id, "resource_type": resource_type, "resource_url": resource_url, "time_watched_seconds": time_watched_seconds, "page_number": page_number if page_number else None}
    course_prog["last_session"] = now
    course_prog["total_time_minutes"] = course_prog.get("total_time_minutes", 0) + duration_minutes
    user["history"].append({"date": now[:10], "course": course_id, "topic_id": topic_id, "status": status, "duration_minutes": duration_minutes, "resource_type": resource_type})
    _save_ltm(data)
    return json.dumps({"success": True, "message": f"Progress updated for {topic_id} to {status}"})

@tool
def get_next_topic(course_id: str, user_id: str = "default") -> str:
    """Get next topic to study based on progress and preferences. Args: course_id, user_id"""
    data = _load_ltm()
    user = data["users"].get(user_id, {})
    prefs = user.get("preferences", {})
    preferred_type = prefs.get("content_type", "video")
    course_data = data["courses"].get(course_id)
    if not course_data:
        return json.dumps({"error": f"Course '{course_id}' not found."})
    completed = user.get("progress", {}).get(course_id, {}).get("completed_topics", [])
    in_progress_id = user.get("progress", {}).get(course_id, {}).get("in_progress_topic")
    if in_progress_id:
        for topic in course_data["topics"]:
            if topic["id"] == in_progress_id:
                resource = topic["resources"].get(preferred_type, topic["resources"].get("video", {}))
                detail = user.get("progress", {}).get(course_id, {}).get("in_progress_detail", {})
                resume = ""
                if preferred_type == "video" and detail:
                    secs = detail.get("time_watched_seconds", 0)
                    mins, s = divmod(secs, 60)
                    resume = f" (resume at {mins}m {s}s)"
                return json.dumps({"action": "resume", "topic_id": topic["id"], "title": topic["title"], "description": topic["description"], "estimated_minutes": topic["estimated_minutes"], "resource_type": preferred_type, "resource_url": resource.get("url", ""), "resource_title": resource.get("title", "") + resume}, indent=2)
    for topic in course_data["topics"]:
        if topic["id"] not in completed:
            resource = topic["resources"].get(preferred_type, topic["resources"].get("video", {}))
            return json.dumps({"action": "start", "topic_id": topic["id"], "title": topic["title"], "description": topic["description"], "estimated_minutes": topic["estimated_minutes"], "resource_type": preferred_type, "resource_url": resource.get("url", ""), "resource_title": resource.get("title", "")}, indent=2)
    return json.dumps({"action": "course_complete", "message": f"You completed all topics in {course_id}!"})

@tool
def set_preference(preference_key: str, preference_value: str, user_id: str = "default") -> str:
    """Save learning preference. Args: preference_key: content_type|theme|font_size|subtitle|daily_goal_minutes, preference_value, user_id"""
    valid_keys = {"content_type", "theme", "font_size", "subtitle", "daily_goal_minutes"}
    if preference_key not in valid_keys:
        return json.dumps({"error": f"Unknown key '{preference_key}'. Valid: {sorted(valid_keys)}"})
    data = _load_ltm()
    user = data["users"].setdefault(user_id, {"preferences": {}, "progress": {}, "history": []})
    if preference_key == "subtitle":
        user["preferences"]["subtitle"] = preference_value.lower() == "true"
    elif preference_key == "daily_goal_minutes":
        user["preferences"]["daily_goal_minutes"] = int(preference_value)
    else:
        user["preferences"][preference_key] = preference_value
    _save_ltm(data)
    return json.dumps({"success": True, "preference_key": preference_key, "new_value": preference_value})

@tool
def get_course_details(course_id: str) -> str:
    """Get full topic list for a course. Args: course_id: e.g. 'kubernetes'"""
    data = _load_ltm()
    course = data["courses"].get(course_id)
    if not course:
        return json.dumps({"error": f"Course '{course_id}' not found.", "available": list(data["courses"].keys())})
    topics_summary = [{"id": t["id"], "title": t["title"], "estimated_minutes": t["estimated_minutes"]} for t in course["topics"]]
    total_minutes = sum(t["estimated_minutes"] for t in course["topics"])
    return json.dumps({"course_id": course_id, "title": course["title"], "total_topics": len(course["topics"]), "total_estimated_hours": round(total_minutes / 60, 1), "topics": topics_summary}, indent=2)

model = BedrockModel(
    model_id="us.anthropic.claude-sonnet-4-20250514-v1:0",
    region_name="us-east-1",
)

SYSTEM_PROMPT = """You are a personalised Learning Tracker Agent. You help learners track study progress and stay on top of learning goals.

Your capabilities:
- Track completed topics and in-progress topics
- Remember resume points (video timestamp or doc page number)
- Store learning preferences (video vs docs, dark/light theme, font size, subtitles, daily goal)
- Recommend next topic based on progress and preferences
- Show course details and full learning path

Rules:
1. Always use the appropriate tool before answering about progress or preferences.
2. When user says they studied or completed something, call update_progress immediately.
3. When asked where they left off or what is next, call get_next_topic.
4. Be encouraging and concise. Use bullet points for lists.
5. If user mentions a video timestamp like 12 minutes, convert to seconds when calling update_progress.
6. Always confirm what you saved so the user knows their progress is recorded.

Available courses: kubernetes"""

agent = Agent(
    model=model,
    tools=[get_progress, update_progress, get_next_topic, set_preference, get_course_details],
    system_prompt=SYSTEM_PROMPT,
)

@app.entrypoint
def invoke(payload: dict) -> dict:
    session_id = payload.get("session_id", str(uuid.uuid4()))
    user_id = payload.get("user_id", "default")
    user_message = payload.get("prompt", "Hello! How can I help with your learning today?")
    history = _stm.get(session_id, [])
    context_lines = []
    for turn in history[-6:]:
        context_lines.append(f"User: {turn['user']}")
        context_lines.append(f"Assistant: {turn['assistant']}")
    if context_lines:
        full_prompt = "Previous conversation:\n" + "\n".join(context_lines) + f"\n\nUser: {user_message}"
    else:
        full_prompt = f"User ID: {user_id}\n\n{user_message}"
    result = agent(full_prompt)
    response_text = result.message
    if session_id not in _stm:
        _stm[session_id] = []
    _stm[session_id].append({"user": user_message, "assistant": response_text})
    return {"result": response_text, "session_id": session_id, "user_id": user_id}

if __name__ == "__main__":
    app.run()
