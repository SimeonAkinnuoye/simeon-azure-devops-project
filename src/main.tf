# 1. Configure the Azure Provider
terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
  }
}

provider "azurerm" {
  features {}
  # If you have multiple subscriptions, you can uncomment the line below and add your ID
  # subscription_id = "xxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
}

# 2. Define the Resource Group
resource "azurerm_resource_group" "main" {
  name     = "simeon_projects_003"
  location = "East US"
}

# 3. Create a Random String for Uniqueness
# Storage account names must be globally unique across ALL of Azure.
resource "random_string" "unique_id" {
  length  = 4
  special = false
  upper   = false
}

# 4. Define your Environments
variable "environments" {
  type    = set(string)
  default = ["qa", "testing", "production"]
}

# 5. Create the Storage Accounts Loop
resource "azurerm_storage_account" "store" {
  for_each = var.environments

  # Naming logic: simeon + environment + random_id
  # Example: simeonproduction9x2a (Total 20 chars, limit is 24)
  name                     = "simeon${each.key}${random_string.unique_id.result}"
  resource_group_name      = azurerm_resource_group.main.name
  location                 = azurerm_resource_group.main.location
  account_tier             = "Standard"

  # Production gets GRS (Geo-Redundant), others get LRS
  account_replication_type = each.key == "production" ? "GRS" : "LRS"

  tags = {
    environment = each.key
    owner       = "Simeon"
  }
}

# 6. Output the created names so you can see them
output "storage_account_names" {
  value = [for sa in azurerm_storage_account.store : sa.name]
}