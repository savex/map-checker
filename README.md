# map-checker
This checker tool is used to verify and validate MCC/MOS cloud product made by Mirantis Inc.
after the deployment using number of routines to create reports

# Structure
Base level tool is built in a way that it can be updated with 'modules' that do specific things and accept own parameters. Each module is dynamically loaded and initialized with own argument parser.
Agent entrypoint is built separately with somewhat plugable arch in mind and has lightweight and fast falcon framework under the hood.

- `agent` - Agent with webserver and REST API
- `cfg_check.py` - Main entrypoint
- `cli` - Main cli parser and subbordinate module entrypoints
- `clients` - Client initialization routines
- `common` - Utils used in the project
- `helpers` - API Interfaces to various utils
- `modules` - Main module structure. Each module should have 'init_parser' function in __init__.py. Functions that starts with 'do_' are mapped as subcommands of a module.
- `nodes.py` - Virtualized Classed to work with Salt and K8s using same set of functions
- `reports` - Classes to create reports

# Background.
Many of our deployments comes with the monitoring solutions, but none of them keeps track of the package versions that is included in release.
And it is very important to have proper package versions. That is critical for cloud stability.
There is more, it is critical to keep track of configuration values for networks (and others too..) in Runtime, in Configuration and at Reclass.

So, this tool here that can do some checks on the cloud that will be handy for:
- Engineers that deployed the clouds and need to be sure that proper versions installed on every node
- Services Team to check cloud at deploy time
- ProdCare engineers that is supporting client environments
- Support team

Main use cases for the map-checker is:
- Generate a package versions report that will show which package versions must be payed attention on: Installed vs Candidates vs Release Notes. This will really help on understanding if some node has some strangely versioned package
- Generate network check against running nodes to collect IPs, mach them into subnets and check MTUs in Runtime (ip a) vs reclass configuration
- MOS Networks got checked for simple matching configuration accross nodes
- Salt: Compare two reclass models recursively (folder1 vs folder2) and generate differences report.
- K8s: Collect info from ceph service 
- K8s: Run synced benchmark against Ceph service installed on the cloud using multiple remotely controlled agents deployed in the cloud as pods

# Installation
It is pretty simple: 
- deploy on cfg node, using root creds, on /root/
```bash
git clone https://github.com/savex/map-checker.git
cd map-checker
virtualenv .cfgcheck
source .cfgcheck/bin/activate
pip install -r requirements.txt
```
- you can check your local.env file for parameters (no need to update for running on cfg node)

# Running
The command is `mos-checker`, the tool's earlier name.

- Packages report (HTML): `mos-checker packages report --html __packages_html_filename.html__`
- Packages report (CSV): `mos-checker packages report --csv __packages_csv_filename.csv__`
- Network check (CLI output): `mos-checker network check`
- Network check (HTML report): `mos-checker network report --html __network_html_filename.html__`
- List folders that can be used for Reclass Compare: `mos-checker reclass list -p __models_path__`
- Compare two Reclass models (file and parameter wise): `mos-checker reclass diff --model1 __model1_path__ --model2 __model2_path__ --html __reclass_html_filename.html__`
- etc...

# External cloud
You can also create your env file to connect to env
 - create your *.env file
   or supply environment vars to module other way
 - in the `env` file set host and user for SSH. 
   For options, use your `~/.ssh/config`
 - if node listing fails, execute `salt-key` on master 
   and create an `etc/nodes.list` file with minions list

# Credits
- Dict merger, thanks to [vincent](http://stackoverflow.com/questions/20656135/python-deep-merge-dictionary-data)
- Nested attribute [getters](https://stackoverflow.com/questions/31174295/getattr-and-setattr-on-nested-subobjects-chained-properties) that using [wonder's](https://stackoverflow.com/questions/31174295/getattr-and-setattr-on-nested-objects/31174427?noredirect=1#comment86638618_31174427) beautiful simplification
- FBosler [retry decorators](https://gist.github.com/FBosler/be10229aba491a8c912e3a1543bbc74e)
- Own Python implementation of [apt's debversion](https://github.com/chaos/apt/blob/master/apt/apt-pkg/deb/debversion.cc#L42) routine originally written in C++

# License
GPL-3.0, see [LICENSE](LICENSE).

Cheers!
