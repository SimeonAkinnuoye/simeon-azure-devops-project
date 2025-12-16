# docs/architecture.py
from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import User
from diagrams.onprem.vcs import Github
from diagrams.azure.devops import Pipelines
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.general import Resourcegroups

# Graph Attributes (Makes it look professional)
graph_attr = {
    "fontsize": "20",
    "bgcolor": "white"
}

with Diagram("Simeon Azure Project Architecture", show=False, direction="LR", graph_attr=graph_attr):

    # 1. The Developer
    dev = User("Simeon\n(Developer)")

    # 2. Source Control
    with Cluster("Version Control"):
        github = Github("GitHub Repo\n(Source Code)")

    # 3. CI/CD Pipeline
    with Cluster("Automation"):
        pipeline = Pipelines("Azure DevOps\n(Build & Deploy)")

    # 4. Azure Cloud Environment
    with Cluster("Microsoft Azure"):
        
        # A. State Management (The "Backend")
        with Cluster("State Management"):
            tf_state = StorageAccounts("Terraform State\n(Locked)")

        # B. The Project Resources
        with Cluster("Resource Group: simeon_projects_001"):
            
            # The 3 Environments
            with Cluster("Storage Environments"):
                qa = StorageAccounts("QA Env\n(LRS)")
                test = StorageAccounts("Testing Env\n(LRS)")
                prod = StorageAccounts("Production Env\n(GRS)")

    # ---------------------------------------------------------
    # FLOW CONNECTIONS
    # ---------------------------------------------------------
    
    # Push Code
    dev >> Edge(label="git push", color="black") >> github
    
    # Trigger Pipeline
    github >> Edge(label="Webhook", color="black") >> pipeline
    
    # Pipeline reads State
    pipeline >> Edge(label="Read/Write State", color="blue", style="dashed") >> tf_state
    
    # Pipeline creates resources
    pipeline >> Edge(label="Terraform Apply", color="darkgreen") >> qa
    pipeline >> Edge(label="Terraform Apply", color="darkgreen") >> test
    pipeline >> Edge(label="Terraform Apply", color="darkgreen") >> prod