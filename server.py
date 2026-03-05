from fastmcp import FastMCP
import httpx
import os

# Inizializza FastMCP
mcp = FastMCP("Bitbucket Assistant")

@mcp.tool()
async def get_bitbucket_prs(workspace: str, repo_slug: str) -> str:
    """Recupera l'elenco delle Pull Request aperte su un repository Bitbucket."""
    token = os.getenv("BITBUCKET_API_TOKEN")
    email = os.getenv("BITBUCKET_EMAIL")

    url = f"https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_slug}/pullrequests"

    async with httpx.AsyncClient() as client:
        # Usa autenticazione Basic con l'API Token
        response = await client.get(url, auth=(email, token))
        return response.text

if __name__ == "__main__":
    mcp.run()
