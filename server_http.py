# server_http.py - HTTP-based MCP server for Natoma deployment
import os
from mcp.server.fastmcp import FastMCP
import uvicorn

from config.roles import UserRole
from tools.sales_rep_tools import SalesRepTools
from tools.sales_manager_tools import SalesManagerTools
from tools.sales_ops_tools import SalesOpsTools
from tools.finance_tools import FinanceTools
from tools.executive_tools import ExecutiveTools

# Configuration: Default user role and ID
# In production, this would come from authentication headers
DEFAULT_ROLE = UserRole.SALES_REP
DEFAULT_USER_ID = 3  # Michael Brown

# Create FastMCP server
mcp = FastMCP("abc-sales-mcp")

# Initialize tools based on role
def get_tools_for_role(role: UserRole, user_id: int):
    """Return appropriate tools based on user role"""
    role_map = {
        UserRole.SALES_REP: SalesRepTools,
        UserRole.SALES_MANAGER: SalesManagerTools,
        UserRole.SALES_OPS: SalesOpsTools,
        UserRole.FINANCE: FinanceTools,
        UserRole.EXECUTIVE: ExecutiveTools
    }
    
    tool_class = role_map.get(role)
    if not tool_class:
        raise ValueError(f"Unsupported role: {role}")
    
    return tool_class(user_id)

# Get tools for default user
current_tools = get_tools_for_role(DEFAULT_ROLE, DEFAULT_USER_ID)

# Register tools dynamically with FastMCP
# We need to register each tool method individually
@mcp.tool()
def view_my_customers(status: str = "All"):
    """View customers assigned to my territories"""
    return current_tools.view_my_customers(status=status)

@mcp.tool()
def view_my_orders(status: str = "All", limit: int = 10):
    """View my sales orders"""
    return current_tools.view_my_orders(status=status, limit=limit)

@mcp.tool()
def create_order(customer_id: int, order_items: list, payment_terms: str = "Net 30", notes: str = ""):
    """Create a new sales order for an assigned customer"""
    return current_tools.create_order(
        customer_id=customer_id,
        order_items=order_items,
        payment_terms=payment_terms,
        notes=notes
    )

@mcp.tool()
def view_products(category: str = "All"):
    """View available products catalog"""
    return current_tools.view_products(category=category)

@mcp.tool()
def view_my_quota():
    """View my sales quota and attainment"""
    return current_tools.view_my_quota()

@mcp.tool()
def view_my_commissions(year: int = None, quarter: int = None):
    """View my commission records"""
    return current_tools.view_my_commissions(year=year, quarter=quarter)

# Create the ASGI application for HTTP
app = mcp.streamable_http_app()

if __name__ == "__main__":
    # Get port from environment variable (Natoma sets this)
    port = int(os.getenv("PORT", 8080))
    
    print(f"🚀 Starting ABC Sales MCP Server")
    print(f"📡 Listening on http://0.0.0.0:{port}")
    print(f"👤 Role: {DEFAULT_ROLE.value}")
    print(f"🔧 Tools: 6 tools registered")
    
    uvicorn.run(
        app,
        host="0.0.0.0",              # Listen on all interfaces (required for Natoma)
        port=port,                   # Use PORT environment variable
        proxy_headers=True,          # Enable proxy header parsing
        forwarded_allow_ips="*"      # Allow all IPs to forward headers (Natoma requirement)
    )

