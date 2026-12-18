import json, os, time, urllib.request
from mcp.server.fastmcp import FastMCP
from trigea import validate
mcp = FastMCP("trigea-sketchup")
def post(path, data):
    token = os.environ["TRIGEA_TOKEN"]
    req = urllib.request.Request("http://127.0.0.1:8765"+path, json.dumps(data).encode(), {"Authorization":"Bearer "+token,"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=5) as response:
        return json.load(response)
def run(op, **args):
    key = post("/submit", {"op":op, **args})["id"]
    for _ in range(120):
        result = post("/status", {"id":key})
        if result["state"] == "done":
            return result["result"]
        if result["state"] == "unknown":
            break
        time.sleep(0.5)
    return {"status":"unknown","job_id":key,"message":"Operation may still execute; inspect model before retrying"}
@mcp.tool()
def get_model_info() -> dict:
    return run("model_info")
@mcp.tool()
def get_selection() -> dict:
    return run("selection")
@mcp.tool()
def list_entities() -> dict:
    return run("entities")
@mcp.tool()
def create_geometry(parts: list[dict], model_guid: str) -> dict:
    """Create boxes in mm; requires approval inside SketchUp."""
    validate({"schema_version":1,"unit":"mm","parts":parts})
    return run("create_boxes", parts=parts, model_guid=model_guid)
@mcp.tool()
def create_component(parts: list[dict], model_guid: str) -> dict:
    validate({"schema_version":1,"unit":"mm","parts":parts})
    return run("create_component", parts=parts, model_guid=model_guid)
@mcp.tool()
def resize_box(persistent_id: int, size: list[float], model_guid: str) -> dict:
    validate({"schema_version":1,"unit":"mm","parts":[{"id":"box","origin":[0,0,0],"size":size}]})
    return run("resize_box", persistent_id=persistent_id, size=size, model_guid=model_guid)
if __name__ == "__main__":
    mcp.run(transport="stdio")
