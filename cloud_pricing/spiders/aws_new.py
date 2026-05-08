'''import requests
import json
from collections import defaultdict

URL = "https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/index.json"

def get_aws_ec2_data():
    response = requests.get(URL)
    data = response.json()

    products = data["products"]

    eu_regions = [
        "EU (Frankfurt)",
        "EU (Ireland)",
        "EU (London)",
        "EU (Milan)",
        "EU (Paris)",
        "Europe (Spain)",
        "EU (Stockholm)",
        "Europe (Zurich)"
    ]

    category_count = defaultdict(int)
    region_count = defaultdict(int)

    for sku, product in products.items():
        attr = product.get("attributes", {})

        # Filter only Linux shared instances
        if (
            attr.get("operatingSystem") == "Linux"
            and attr.get("tenancy") == "Shared"
            and attr.get("preInstalledSw") == "NA"
            and attr.get("capacitystatus") == "Used"
        ):
            region = attr.get("location")

            if region in eu_regions:
                instance_type = attr.get("instanceType", "")

                # Count region
                region_count[region] += 1

                # Categorize
                if instance_type.startswith(("m", "t")):
                    category_count["General purpose"] += 1
                elif instance_type.startswith("c"):
                    category_count["Compute optimized"] += 1
                elif instance_type.startswith("r"):
                    category_count["Memory optimized"] += 1
                elif instance_type.startswith(("i", "d", "h")):
                    category_count["Storage optimized"] += 1
                elif instance_type.startswith(("p", "g", "f")):
                    category_count["Accelerated computing"] += 1

    return category_count, region_count


if __name__ == "__main__":
    category, region = get_aws_ec2_data()

    print("\n🔹 Category Counts:")
    for k, v in category.items():
        print(f"{k}: {v}")

    print("\n🔹 Region Counts:")
    for k, v in region.items():
        print(f"{k}: {v}")

    print("\n🔹 Total EU Count:", sum(region.values()))'''