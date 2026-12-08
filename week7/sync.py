#!/usr/bin/env python3
"""Week 7 lab, Steps 5 and 6: read EVERY device from the lab API, however it misbehaves.

Run it in the client container:
    export LAB_USERNAME=netops LAB_PASSWORD=netops-pass   # in the environment, never in this file
    python3 inventory.py

It writes devices.json and prints how many devices each site has. Two parts are yours to write:
get_page() and get_all(). Look for TODO.
"""
import json
import os
import random
import sys
import time
from collections import Counter

import requests

API = os.environ.get("LAB_API_URL", "http://api:8000")


class Client:
    """A logged-in session with the lab API."""

    def __init__(self, config_file:str = "intent.yaml"):
        self.token = None
        self.requests = 0  # how many HTTP requests this client sent, retries included
        self.config_file = config_file
    def login(self):
        """Get a fresh token, with the username and password from the environment."""
        try:
            user, password = os.environ["LAB_USERNAME"], os.environ["LAB_PASSWORD"]
        except KeyError:
            sys.exit("Set LAB_USERNAME and LAB_PASSWORD in the environment first.")
        r = requests.post(f"{API}/api/v1/auth/token", json={"username": user, "password": password}, timeout=5)
        r.raise_for_status()
        self.token = r.json()["token"]
        print(f"logged in as {user}")

    def get_page(self, url):
        """GET one URL and return the response once it's a success (2xx).

        TODO (lab): send the request with your token, then deal with what comes back:
          - 401: the token has expired (Step 6) — log in again, and send the same request again;
          - 429: wait the seconds in Retry-After, then send the same request again;
          - 503, or no response at all (requests.ConnectionError, requests.Timeout): wait, then
            try again — 1 s, then 2, 4, 8… plus a little randomness — and give up after 6 tries;
          - anything else that isn't a success: stop, loudly (r.raise_for_status()).
        Count every request you send in self.requests.
        """
        if self.token is None:
            self.login()
        # TODO: your code here
        retries = 0

        while True: 
            #print(url)
            try:
                HEADERS = {"Authorization": f"Bearer {self.token}"}
                # Repeat until response succeed
                response = requests.get(url,headers=HEADERS, timeout = 1)
                self.requests += 1
            except requests.exceptions.Timeout as e:
                print(f"Request timeout")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break
            except requests.exceptions.ConnectionError as e:
                print(f"Connection error")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break # stop after 6 tries
            else:
                if response.status_code == 429:
                    # need to wait a bit
                    delay = int(response.headers["Retry-After"])
                    #print("Sleeping ",delay)
                    time.sleep(delay)
                    continue
                elif response.status_code == 401:
                    # token expired
                    self.login()
                    continue
                elif response.status_code == 503:
                    if retries < 6:
                        retries += 1
                        continue
                    else:
                        response.raise_for_status() # stop after 6 tries
                        break # stop after 6 tries
                else:
                    break
        
        return response

    def delete_page(self, url):
        if self.token is None:
            self.login()
        # TODO: your code here
        retries = 0

        while True: 
            #print(url)
            try:
                HEADERS = {"Authorization": f"Bearer {self.token}"}
                # Repeat until response succeed
                response = requests.delete(url,headers=HEADERS, timeout = 1)
                self.requests += 1
            except requests.exceptions.Timeout as e:
                print(f"Request timeout")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break
            except requests.exceptions.ConnectionError as e:
                print(f"Connection error")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break # stop after 6 tries
            else:
                if response.status_code == 429:
                    # need to wait a bit
                    delay = int(response.headers["Retry-After"])
                    #print("Sleeping ",delay)
                    time.sleep(delay)
                    continue
                elif response.status_code == 401:
                    # token expired
                    self.login()
                    continue
                elif response.status_code == 503:
                    if retries < 6:
                        retries += 1
                        continue
                    else:
                        response.raise_for_status() # stop after 6 tries
                        break # stop after 6 tries
                else:
                    break
        
    def put_page(self, url, body):
        """GET one URL and return the response once it's a success (2xx).

        TODO (lab): send the request with your token, then deal with what comes back:
          - 401: the token has expired (Step 6) — log in again, and send the same request again;
          - 429: wait the seconds in Retry-After, then send the same request again;
          - 503, or no response at all (requests.ConnectionError, requests.Timeout): wait, then
            try again — 1 s, then 2, 4, 8… plus a little randomness — and give up after 6 tries;
          - anything else that isn't a success: stop, loudly (r.raise_for_status()).
        Count every request you send in self.requests.
        """
        if self.token is None:
            self.login()
        # TODO: your code here
        retries = 0

        while True: 
            try:
                HEADERS = {"Authorization": f"Bearer {self.token}"}
                # Repeat until response succeed
                response = requests.put(url,headers=HEADERS, timeout = 1, json = body)
                self.requests += 1
            except requests.exceptions.Timeout as e:
                print(f"Request timeout")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break
            except requests.exceptions.ConnectionError as e:
                print(f"Connection error")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break # stop after 6 tries
            else:
                if response.status_code == 429:
                    # need to wait a bit
                    delay = int(response.headers["Retry-After"])
                    #print("Sleeping ",delay)
                    time.sleep(delay)
                    continue
                elif response.status_code == 401:
                    # token expired
                    self.login()
                    continue
                elif response.status_code == 503:
                    if retries < 6:
                        retries += 1
                        continue
                    else:
                        response.raise_for_status() # stop after 6 tries
                        break # stop after 6 tries
                else:
                    break
        
    def post_page(self, url, body, additional_headers=None):
        if self.token is None:
            self.login()
        # TODO: your code here
        retries = 0

        while True: 
            #print(url)
            try:
                if additional_headers is not None:
                    HEADERS = additional_headers
                else:
                    HEADERS = {}
                HEADERS["Authorization"] = f"Bearer {self.token}"
                # Repeat until response succeed
                response = requests.post(url,headers=HEADERS, timeout = 1, json=body)
                self.requests += 1
            except requests.exceptions.Timeout as e:
                print(f"Request timeout")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break
            except requests.exceptions.ConnectionError as e:
                print(f"Connection error")
                if retries < 6:
                    retries += 1
                    continue
                else:
                    response.raise_for_status() # stop after 6 tries
                    break # stop after 6 tries
            else:
                if response.status_code == 429:
                    # need to wait a bit
                    delay = int(response.headers["Retry-After"])
                    #print("Sleeping ",delay)
                    time.sleep(delay)
                    continue
                elif response.status_code == 401:
                    # token expired
                    self.login()
                    continue
                elif response.status_code == 503:
                    if retries < 6:
                        retries += 1
                        continue
                    else:
                        response.raise_for_status() # stop after 6 tries
                        break # stop after 6 tries
                elif response.status_code == 422:
                    print("The data is invalid or Invalid Entry")
                    response.raise_for_status()
                    break
                else:
                    break
        
    def get_all_devices(self):
        """Follow the pages from url to the end. Return (all the items, the X-Total-Count header).

        TODO (lab): call get_page() for the first URL, collect its "items", and keep going with
        the response's "next" URL until it's null. Read X-Total-Count from the first response.
        """
        items, total = [], None
        # TODO: your code here
        current_url = f"{API}/api/v1/devices?limit=10"
        while True:
            try:
                response = self.get_page(current_url)
            except requests.exceptions.HTTPError as e:
                continue # repeat loop
            response_json = response.json()
            current_items = response_json["items"]

            items += current_items
            if total == None: total = response.headers["X-Total-Count"]
            #print(items, total)
            current_url = response_json["next"]
            if current_url == None: break

        if total is None or len(items) != int(total):
            raise("The count doesn't match X-Total-Count: some devices are missing.")
        return items, total
    
    def get_all_vlans(self):
        current_url = f"{API}/api/v1/vlans"
        # no need to worry about next. See the src code
        vlans = []
        try:
            response = self.get_page(current_url)
        except requests.exceptions.HTTPError as e:
            print("Failed to fetch the API. Is the API server online?")
            return vlans
               
        response_json = response.json()
        vlans = response_json["items"]

        return vlans
    def get_all_acl(self):
        current_url = f"{API}/api/v1/acl/entries"
        acls = []
        try:
            response = self.get_page(current_url)
        except requests.exceptions.HTTPError as e:
            print("Failed to fetch the API. Is the API server online?")
            return acls
               
        response_json = response.json()
        acls = response_json["items"]

        return acls

    def diff(self):
        # current config
        #devices = self.get_all_devices()
        vlans = self.get_all_vlans()
        acls = self.get_all_acl()

        # desired config
        import yaml
        with open(self.config_file, 'r') as file:
            config = yaml.safe_load(file)
        desired_vlans = config["vlans"]
        desired_acls = config["acl"]

        #print("Devices: ", devices)
        #print("Vlans: ", vlans)
        #print("Acls: ", acls)
        #print("Configuration: ", config)

        # Check VLANs and VLAN names
        missing_vlans = []
        must_rename_vlans = []
        remove_vlans = []

        # More efficient
        desired_vlan_ids = []
        desired_vlan_names = []
        for vlan in desired_vlans:
            desired_vlan_ids.append(vlan["id"])
            desired_vlan_names.append(vlan["name"])

        for vlan in vlans:
            vid = vlan["id"]
            name = vlan["name"]
            # Check if vlan number is used
            if vid in desired_vlan_ids:
                # Check if vlan number corresponds with correct name
                index = desired_vlan_ids.index(vid)
                new_name = desired_vlan_names[index]
                if name == new_name:
                    print(f"VLAN {vid} already exist. Name is {name}")
                else:
                    print(f"VLAN {vid} already exist. Name must be changed from {name} to {new_name}")
                    must_rename_vlans.append((vid,name,new_name))
                # remove the vlan
                desired_vlan_ids.remove(vid)
                desired_vlan_names.remove(new_name)
            else:
                remove_vlans.append((vid,name))
        if len(desired_vlan_ids) >0:
            for index, vid in enumerate(desired_vlan_ids):
                print(f"VLAN {vid} is missing from current network.")
                missing_vlans.append((vid, desired_vlan_names[index]))
        # ACL
        acl_flag = False # Since we cannot modify ACL, we need to delete ACLs beginning from the first wrong ACL.
        desired_acl_copy = desired_acls.copy()
        modify_acl, remove_acl, missing_acl = [], [], []

        # acl id is not always say increasing in order
        acl_position, desired_acl_position = 0,0
        #print(desired_acls)
        for acl in acls:
           acl_id = acl["id"]
           action = acl["action"]
           src = acl["src"]
           dst = acl["dst"]
           protocol = acl["protocol"]
           port = acl["port"]
           desc = acl["description"]
           #print(acl)
           if len(desired_acls) <= desired_acl_position:
               print("ACL in final desired state has been checked fully.")
               break
           current_desired = desired_acls[desired_acl_position]
           current_desired_id = current_desired["id"]
           desired_action = current_desired["action"]
           desired_src = current_desired["src"]
           desired_dst = current_desired["dst"]
           desired_protocol = current_desired.get("protocol", "any")
           desired_port = current_desired.get("port", None)
           desired_desc = current_desired["description"]
           if acl_flag:
               print(f"Previous ACL is wrong. ACL {acl_id} must be removed.")
               remove_acl.append(acl_id)
               missing_acl.append((desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc))
               desired_acl_copy.remove(current_desired)
           elif (action, src, dst, protocol, port, desc) == (desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc):
               print(f"ACL {acl_id} matches! Description is {desc}")
               desired_acl_copy.remove(current_desired)
           else:
               acl_flag = True
               print(f"One or more ACL information of ACL {acl_id} does not match with {desired_desc}")
               #modify_acl.append((acl_id, desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc))
               remove_acl.append(acl_id)
               missing_acl.append((desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc))

               desired_acl_copy.remove(current_desired)
           acl_position += 1
           desired_acl_position += 1

        while len(acls) > acl_position:
            # means that there is still ACL but no more desired ACL (More ACL than there should be)
            remove_acl.append(acls[acl_position]["id"])
            acl_position += 1

        if len(desired_acl_copy) >0:
            # There is more desired ACL
            for current_desired in desired_acl_copy:
                desired_action = current_desired["action"]
                desired_src = current_desired["src"]
                desired_dst = current_desired["dst"]
                desired_protocol = current_desired.get("protocol", "any")
                desired_port = current_desired.get("port", None)
                desired_desc = current_desired["description"]
                print(f"ACL {desired_desc} is missing")
                missing_acl.append((desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc))

        return (must_rename_vlans, remove_vlans, missing_vlans, modify_acl, remove_acl, missing_acl)

    def dry_run(self):
        must_rename_vlans, remove_vlans, missing_vlans, modify_acl, remove_acl, missing_acl = self.diff()
        print("VLANs to be renamed: ", must_rename_vlans)
        print("VLANs to be removed: ", remove_vlans)
        print("Missing VLANs: ", missing_vlans)
         
        print("ACLs to be modified: ", modify_acl)
        print("ACLs to be removed: ", remove_acl)
        print("Missing ACLs: ", missing_acl)
    
    def rename_vlan(self, vid, old_name, new_name):
        current_url = f"{API}/api/v1/vlans/{vid}"
        body = {"name": new_name}
        try:
            self.put_page(current_url, body)
        except:
            raise("URL unreachable. Check if API server is online")
        print(f"Renamed vlan {vid} from {old_name} to {new_name}")

    def remove_vlan(self, vid):
        # sanity
        if vid == 1: 
            print("Cannot delete VLAN 1")
            return
        current_url = f"{API}/api/v1/vlans/{vid}"
        try:
            self.delete_page(current_url)
        except:
            raise("URL unreachable. Check if API server is online")
        print(f"Deleted vlan {vid}")
    def add_vlan(self, vid, name):

        current_url = f"{API}/api/v1/vlans/{vid}"
        body = {"name": name}
        try:
            self.put_page(current_url, body)
        except:
            raise("URL unreachable. Check if API server is online")
        print(f"Created new vlan {vid}")

    def modify_acl(self, id, action, src, dst, protocol, port, description):
        current_url = f"{API}/api/v1/acl/entries"
        body = {"action": action, "src": src, "dst": dst, "description": description}
        if protocol:
            body["protocol"] = protocol
        if port:
            body["port"] = port
        
        try:
            self.post_page(current_url, body)
        except:
            raise("URL unreachable. Check if API server is online")
        print(f"Created new acl {action} {src} -> {dst} {protocol}.")

    def remove_acl(self,id):
        current_url = f"{API}/api/v1/acl/entries/{id}"

        try:
            self.delete_page(current_url)
        except:
            raise("URL unreachable. Check if API server is online")
        print(f"Deleted ACL {id}")

    def add_acl(self, action, src, dst, protocol, port, description):
        current_url = f"{API}/api/v1/acl/entries"
        body = {"action": action, "src": src, "dst": dst, "description": description}
        if protocol:
            body["protocol"] = protocol
        if port:
            body["port"] = port
        import hashlib
        try:
            self.post_page(current_url, body, additional_headers={"Idempotency-Key": hashlib.md5(str(body).encode('utf-8')).hexdigest()})
        except requests.exceptions.HTTPError as e:
            print(str(e))
        except Exception:
            raise("URL unreachable. Check if API server is online")
        print(f"Created new acl {action} {src} -> {dst} {protocol}.")

    def sync(self):
        # check changes
        must_rename_vlans, remove_vlans, missing_vlans, modify_acl, remove_acl, missing_acl = self.diff()
        
        print("VLANs to be renamed: ", must_rename_vlans)
        print("VLANs to be removed: ", remove_vlans)
        print("Missing VLANs: ", missing_vlans)
         
        print("ACLs to be modified: ", modify_acl)
        print("ACLs to be removed: ", remove_acl)
        print("Missing ACLs: ", missing_acl)
        
        if must_rename_vlans == remove_vlans == missing_vlans == modify_acl == remove_acl == missing_acl == []:
            print("Congrats! Current network is consistent with desired configuration")
            return
        #apply changes
        print("==========Modifying==========")
        for vid, old_name, new_name in must_rename_vlans:
            self.rename_vlan(vid, old_name, new_name)
        for vid, _ in remove_vlans:
            self.remove_vlan(vid)
        for vid, name in missing_vlans:
            self.add_vlan(vid, name)
        for acl_id, desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc in modify_acl:
            self.modify_acl(acl_id, desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc)
        for vid in remove_acl:
            self.remove_acl(vid)
        for desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc in missing_acl:
            self.add_acl(desired_action, desired_src, desired_dst, desired_protocol, desired_port, desired_desc)
        # check changes
        
        print("===========AFTER MODIFICATION==================")
        must_rename_vlans, remove_vlans, missing_vlans, modify_acl, remove_acl, missing_acl = self.diff()
        print("VLANs to be renamed: ", must_rename_vlans)
        print("VLANs to be removed: ", remove_vlans)
        print("Missing VLANs: ", missing_vlans)
         
        print("ACLs to be modified: ", modify_acl)
        print("ACLs to be removed: ", remove_acl)
        print("Missing ACLs: ", missing_acl)
        if must_rename_vlans == remove_vlans == missing_vlans == modify_acl == remove_acl == missing_acl == []:
            print("Modification is successful!")
        else:
            print("Modification failed!")
        
def main():
    c = Client(args.config_file)
    """devices, total = c.get_all_devices()
    if not devices:
        sys.exit("get_all() returned no devices: write get_page() and get_all() first (look for TODO).")
    with open("devices.json", "w") as f:
        json.dump(devices, f, indent=2)
    print(f"{len(devices)} devices read (the API says {total}), in {c.requests} requests; saved devices.json")
    for site, n in sorted(Counter(d["site"] for d in devices).items()):
        print(f"  {site}: {n}")
    if total is None or len(devices) != int(total):
        sys.exit("The count doesn't match X-Total-Count: some devices are missing.")"""
    #c.dry_run()
    #c.add_vlan(100, "test")
    #c.remove_vlan(100)
    if args.dry_run:
        c.dry_run()
    else:
        c.sync()
    #c.add_acl("deny","10.88.30.0/24",  "10.88.20.0/24", "tcp", 23,"guests-no-telnet")
    #print(vlans)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("config_file", help="YAML file of network config")
    parser.add_argument("--dry-run", help="Check and build the state without interacting with API", action="store_true")
    args = parser.parse_args()
    main()
