# ABC Sales MCP Server - Natoma Deployment

This is the Natoma-ready version of the ABC Sales MCP server, configured for HTTP-based deployment.

## 📁 Project Structure

```
abc-sales-mcp-natoma/
├── server_http.py          # HTTP-based MCP server (FastMCP + uvicorn)
├── Procfile               # Natoma deployment configuration
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (database credentials)
├── config/                # Database and role configuration
│   ├── __init__.py
│   ├── database.py
│   └── roles.py
└── tools/                 # Role-based MCP tools
    ├── __init__.py
    ├── base_tool.py
    ├── sales_rep_tools.py
    ├── sales_manager_tools.py
    ├── sales_ops_tools.py
    ├── finance_tools.py
    └── executive_tools.py
```

## 🚀 Local Testing

Before deploying to Natoma, test locally:

### 1. Install Dependencies

```powershell
cd abc-sales-mcp-natoma
pip install -r requirements.txt
```

### 2. Set Environment Variables

Make sure your `.env` file contains:
```
DB_HOST=your-database-host
DB_PORT=5432
DB_NAME=abc_company_sales
DB_USER=admin
DB_PASSWORD=your-password
```

### 3. Run Locally

```powershell
python server_http.py
```

Server will start at: `http://localhost:8080`

### 4. Test with curl

```powershell
curl http://localhost:8080/health
```

## 📤 Deploying to Natoma

### Step 1: Push to GitHub

```powershell
git add abc-sales-mcp-natoma/
git commit -m "Add Natoma-ready MCP server"
git push origin dev
```

### Step 2: Configure Natoma

1. **Go to Natoma Dashboard** → Custom Apps → Repository
2. **Select Repository**: `Deloitte-US-Consulting/nhim_acceleratorstools_ai`
3. **Branch**: `dev`
4. **Root Directory**: `abc-sales-mcp-natoma`
5. **Build Method**: Source Code (Python)

### Step 3: Environment Variables

Add these in Natoma's environment settings:

| Variable | Value |
|----------|-------|
| `DB_HOST` | Your PostgreSQL host |
| `DB_PORT` | `5432` |
| `DB_NAME` | `abc_company_sales` |
| `DB_USER` | `admin` |
| `DB_PASSWORD` | Your database password |
| `SALES_REP_USER` | `michael_brown` |
| `SALES_REP_PASSWORD` | `changeme123` |
| (Add all other role users...) | |

### Step 4: Deploy

Click **Deploy** in Natoma. The platform will:
1. Clone your repository
2. Install dependencies from `requirements.txt`
3. Start server using the `Procfile` command
4. Make it available at a public URL

## 🔐 Security Notes

### Multi-Layer Security

1. **Database Level**: PostgreSQL GRANT permissions per role
2. **Application Level**: Python tool restrictions
3. **Network Level**: Natoma handles HTTPS/TLS

### Role Configuration

Current default in `server_http.py`:
```python
DEFAULT_ROLE = UserRole.SALES_REP
DEFAULT_USER_ID = 3  # Michael Brown
```

**For Production**: Modify `server_http.py` to extract role from:
- HTTP headers (e.g., `X-User-Role`, `X-User-ID`)
- JWT tokens
- OAuth claims
- Natoma's authentication headers

## 🛠️ Customization

### Changing Default User Role

Edit `server_http.py`:
```python
# Line 13-14
DEFAULT_ROLE = UserRole.SALES_MANAGER  # Change this
DEFAULT_USER_ID = 1  # John Smith
```

### Adding Authentication

To add user authentication, modify `server_http.py` to read from request headers:

```python
from fastapi import Request

@mcp.tool()
async def some_tool(request: Request, **kwargs):
    # Extract user from headers
    user_id = request.headers.get("X-User-ID")
    user_role = request.headers.get("X-User-Role")
    
    # Initialize tools for that user
    tools = get_tools_for_role(UserRole(user_role), int(user_id))
    # ... rest of logic
```

## 📊 Monitoring

### Health Check Endpoint

FastMCP automatically provides: `GET /health`

### Logs

Check Natoma dashboard for:
- Deployment logs
- Runtime logs
- Error traces

## 🔄 Updates

To update the deployed server:

1. Make changes locally
2. Test with `python server_http.py`
3. Push to GitHub:
   ```powershell
   git add .
   git commit -m "Update MCP server"
   git push
   ```
4. Natoma auto-deploys on push (if configured)

## 🐛 Troubleshooting

### Server won't start

- Check Natoma logs for errors
- Verify all environment variables are set
- Test database connection from Natoma (if possible)

### Tools not working

- Verify `.env` file has correct database credentials
- Check PostgreSQL allows connections from Natoma's IPs
- Review tool definitions in `tools/` directory

### Port issues

- Natoma sets `$PORT` environment variable
- Don't hardcode port 8080 (use `os.getenv("PORT", 8080)`)

## 📚 Resources

- [Natoma Documentation](https://docs.natoma.ai)
- [FastMCP Documentation](https://github.com/jlowin/fastmcp)
- [MCP Protocol Specification](https://modelcontextprotocol.io)

## 🆘 Support

For issues:
1. Check Natoma deployment logs
2. Test locally first with `python server_http.py`
3. Verify database connectivity
4. Review role permissions in PostgreSQL
