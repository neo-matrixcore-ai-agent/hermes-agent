#!/usr/bin/env python3
"""
MCP Server Management Utility
Manages Model Context Protocol servers for the three AI agents:
- Aider, OpenCode, OpenHands
"""

import os
import json
import subprocess
import sys
from pathlib import Path

class MCPManager:
    def __init__(self):
        self.config_dir = Path.home() / ".hermes" / "mcp"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.servers_file = self.config_dir / "mcp_servers.json"
        self.servers = self.load_servers()
    
    def load_servers(self):
        """Load MCP servers configuration."""
        if self.servers_file.exists():
            with open(self.servers_file, 'r') as f:
                return json.load(f)
        return {"servers": []}
    
    def save_servers(self):
        """Save MCP servers configuration."""
        with open(self.servers_file, 'w') as f:
            json.dump(self.servers, f, indent=2)
    
    def add_server(self, name, transport, command, args=None, env=None):
        """Add a new MCP server."""
        server = {
            "name": name,
            "transport": transport,
            "command": command,
            "args": args or [],
            "env": env or {},
            "enabled": True
        }
        
        # Check if server already exists
        for i, s in enumerate(self.servers["servers"]):
            if s["name"] == name:
                self.servers["servers"][i] = server
                break
        else:
            self.servers["servers"].append(server)
        
        self.save_servers()
        print(f"MCP server '{name}' added/updated.")
    
    def remove_server(self, name):
        """Remove an MCP server."""
        self.servers["servers"] = [s for s in self.servers["servers"] if s["name"] != name]
        self.save_servers()
        print(f"MCP server '{name}' removed.")
    
    def list_servers(self):
        """List all MCP servers."""
        if not self.servers["servers"]:
            print("No MCP servers configured.")
            return
        
        print("MCP Servers:")
        for server in self.servers["servers"]:
            status = "ENABLED" if server["enabled"] else "DISABLED"
            print(f"  {server['name']} ({server['transport']}) - {status}")
            print(f"    Command: {server['command']} {' '.join(server['args'])}")
    
    def enable_server(self, name):
        """Enable an MCP server."""
        for server in self.servers["servers"]:
            if server["name"] == name:
                server["enabled"] = True
                self.save_servers()
                print(f"MCP server '{name}' enabled.")
                return
        print(f"MCP server '{name}' not found.")
    
    def disable_server(self, name):
        """Disable an MCP server."""
        for server in self.servers["servers"]:
            if server["name"] == name:
                server["enabled"] = False
                self.save_servers()
                print(f"MCP server '{name}' disabled.")
                return
        print(f"MCP server '{name}' not found.")
    
    def generate_openhands_config(self):
        """Generate OpenHands MCP configuration."""
        config = {"mcp": {"servers": {}}}
        for server in self.servers["servers"]:
            if server["enabled"]:
                config["mcp"]["servers"][server["name"]] = {
                    "transport": server["transport"],
                    "command": server["command"],
                    "args": server["args"],
                    "env": server["env"]
                }
        
        config_file = self.config_dir / "openhands_mcp.json"
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"OpenHands MCP config generated at {config_file}")
        return config_file
    
    def generate_opencode_config(self):
        """Generate OpenCode MCP configuration."""
        # OpenCode uses a different format
        servers_list = []
        for server in self.servers["servers"]:
            if server["enabled"]:
                servers_list.append({
                    "name": server["name"],
                    "transport": server["transport"],
                    "command": server["command"],
                    "args": server["args"],
                    "env": server["env"]
                })
        
        config = {"mcpServers": {s["name"]: s for s in servers_list}}
        config_file = self.config_dir / "opencode_mcp.json"
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"OpenCode MCP config generated at {config_file}")
        return config_file
    
    def test_server(self, name):
        """Test an MCP server connection."""
        # This would actually test the connection, but for now just show info
        for server in self.servers["servers"]:
            if server["name"] == name:
                print(f"Testing MCP server '{name}':")
                print(f"  Transport: {server['transport']}")
                print(f"  Command: {server['command']} {' '.join(server['args'])}")
                print(f"  Environment: {server['env']}")
                print(f"  Enabled: {server['enabled']}")
                print("  Status: Connection test would be performed here.")
                return
        print(f"MCP server '{name}' not found.")

def main():
    """Main CLI interface."""
    import argparse
    
    parser = argparse.ArgumentParser(description="MCP Server Manager for AI Agents")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Add server
    add_parser = subparsers.add_parser("add", help="Add a new MCP server")
    add_parser.add_argument("name", help="Server name")
    add_parser.add_argument("transport", help="Transport type (stdio, sse, etc.)")
    add_parser.add_argument("command", help="Command to run the server")
    add_parser.add_argument("--args", nargs="*", help="Arguments for the command", default=[])
    add_parser.add_argument("--env", nargs="*", help="Environment variables in KEY=VALUE format", default=[])
    
    # Remove server
    subparsers.add_parser("remove", help="Remove an MCP server").add_argument("name", help="Server name")
    
    # List servers
    subparsers.add_parser("list", help="List all MCP servers")
    
    # Enable/disable server
    enable_parser = subparsers.add_parser("enable", help="Enable an MCP server")
    enable_parser.add_argument("name", help="Server name")
    
    disable_parser = subparsers.add_parser("disable", help="Disable an MCP server")
    disable_parser.add_argument("name", help="Server name")
    
    # Test server
    test_parser = subparsers.add_parser("test", help="Test an MCP server")
    test_parser.add_argument("name", help="Server name")
    
    # Generate configs
    subparsers.add_parser("gen-openhands", help="Generate OpenHands MCP configuration")
    subparsers.add_parser("gen-opencode", help="Generate OpenCode MCP configuration")
    
    args = parser.parse_args()
    
    manager = MCPManager()
    
    if args.command == "add":
        # Parse environment variables
        env = {}
        for env_var in args.env:
            if "=" in env_var:
                key, value = env_var.split("=", 1)
                env[key] = value
        
        manager.add_server(args.name, args.transport, args.command, args.args, env)
    
    elif args.command == "remove":
        manager.remove_server(args.name)
    
    elif args.command == "list":
        manager.list_servers()
    
    elif args.command == "enable":
        manager.enable_server(args.name)
    
    elif args.command == "disable":
        manager.disable_server(args.name)
    
    elif args.command == "test":
        manager.test_server(args.name)
    
    elif args.command == "gen-openhands":
        manager.generate_openhands_config()
    
    elif args.command == "gen-opencode":
        manager.generate_opencode_config()
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()