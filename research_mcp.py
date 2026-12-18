from mcp.server.fastmcp import FastMCP
import research_engine as r
mcp=FastMCP("trigea-research")
@mcp.tool()
def list_technical_sources()->dict:
    return r.catalog()
@mcp.tool()
def register_reference(id:str,title:str,publisher:str,url:str,edition:str,section:str,access:str,disposition:str,reason:str)->dict:
    return r.source(id,title,publisher,url,edition,section,access,disposition,reason)
@mcp.tool()
def register_evidence(id:str,source_id:str,locator:str,summary:str,applicability:str)->dict:
    return r.evidence(id,source_id,locator,summary,applicability)
@mcp.tool()
def validate_specification(id:str,target:str,expected:float,observed:float,tolerance:float,unit:str,evidence_ids:list[str],revision:str,method:str="equal")->dict:
    return r.check(id,target,expected,observed,tolerance,unit,evidence_ids,revision,method)
@mcp.tool()
def generate_technical_report(revision:str)->dict:
    return r.report(revision)
@mcp.tool()
def get_research_registry()->dict:
    return r.registry()
@mcp.tool()
def search_technical_sources(query:str)->dict:
    from research_provider import search
    return search(query)
@mcp.tool()
def fetch_document(url:str)->dict:
    from research_provider import fetch
    return fetch(url)
if __name__=="__main__":
    mcp.run(transport="stdio")
