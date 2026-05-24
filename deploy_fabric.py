import json
import time

def load_source_of_truth():
    """Simulates querying a Source of Truth like NetBox via REST API."""
    print("[1/4] Fetching desired state from Source of Truth (NetBox Mock)...")
    time.sleep(1) # Simulates network latency
    with open("mock_data.json", "r") as file:
        data = json.load(file)
    print(f" -> Found device: {data['netbox_device']['name']} at Metro: {data['netbox_device']['site']}")
    return data

def build_equinix_fabric_payload(data):
    """Structures data into a valid Equinix Fabric API v4 connection object."""
    print("\n[2/4] Compiling data into Equinix Fabric API v4 schema...")
    time.sleep(1)
    
    fabric_request = data["equinix_fabric_request"]
    
    # This structure mirrors the official Equinix Fabric v4 JSON payload spec
    payload = {
        "name": fabric_request["connection_name"],
        "type": "EVPL_VC",
        "bandwidth": fabric_request["bandwidth_mbps"],
        "notifications": [
            {
                "type": "EMAIL",
                "emails": [fabric_request["notifications_email"]]
            }
        ],
        "metroCode": fabric_request["metro_code"]
    }
    return payload

def simulate_api_call(payload):
    """Simulates sending a POST request to ://equinix.com."""
    print("\n[3/4] Initializing HTTPS POST to Equinix Fabric API Endpoint...")
    time.sleep(1.5)
    
    # Mocking a successful HTTP 201 Created response from Equinix
    mock_response = {
        "status": 201,
        "message": "Connection Provisioning Initiated Successfully",
        "connectionId": "eqx-fab-abc123xyz789",
        "href": "https://://equinix.com/eqx-fab-abc123xyz789"
    }
    
    print(" -> Payload validated against API Schema.")
    print(f" -> Equinix Response Status: {mock_response['status']} - Created")
    print(f" -> Assigned Connection ID: {mock_response['connectionId']}")
    return mock_response

def run_post_check():
    """Simulates using Netmiko/Ansible to verify the new virtual circuit state."""
    print("\n[4/4] Triggering automated post-check (Netmiko/Ansible emulation)...")
    time.sleep(1)
    print(" -> Establishing SSH connection to edge-router-01...")
    print(" -> 'show interface description' matches Equinix circuit.")
    print("[SUCCESS] Pipeline completed. Interface is UP/UP. Network state verified.")

if __name__ == "__main__":
    print("=== EQUINIX NETDEVOPS PIPELINE PROTOTYPE ===")
    
    # Run the automated pipeline steps
    sot_data = load_source_of_truth()
    api_payload = build_equinix_fabric_payload(sot_data)
    
    # Pretty print the generated JSON payload
    print(json.dumps(api_payload, indent=2))
    
    simulate_api_call(api_payload)
    run_post_check()
