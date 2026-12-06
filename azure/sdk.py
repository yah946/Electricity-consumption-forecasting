from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential

ml_client = MLClient(
    DefaultAzureCredential(),
    subscription_id="59b3f2eb-caba-469e-afca-cde678d49c24",
    resource_group_name="artiSehrane",
    workspace_name="scmlworkspace"
)

print(ml_client.workspace_name)

for compute in ml_client.compute.list():
    print(compute.name, compute.type, compute.size)