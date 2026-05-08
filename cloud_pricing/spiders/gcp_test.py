'''import scrapy
from google.cloud import billing_v1


class GcpSpider(scrapy.Spider):
    name = "gcp_c4_price"

    regions = [
        "europe-central2",
        "europe-southwest1",
        "europe-west1",
        "europe-west2",
        "europe-west3",
        "europe-west4",
        "europe-west6",
        "europe-west8",
        "europe-west9",
        "europe-north1",
        "europe-north2"
    ]

    def start_requests(self):
        yield scrapy.Request(
            url="https://cloud.google.com/compute/docs/general-purpose-machines",
            callback=self.parse
        )

    
    def get_c4_prices(self):
        client = billing_v1.CloudCatalogClient()

        service_name = None
        for s in client.list_services():
            if "Compute Engine" in s.display_name:
                service_name = s.name
                break

        skus = client.list_skus(parent=service_name)

        price_map = {}

        for sku in skus:
            desc = sku.description.lower()

            
            if "c4-standard" not in desc:
                continue

            for region in sku.service_regions:
                if region not in self.regions:
                    continue

                try:
                    pricing_info = sku.pricing_info[0]
                    tier = pricing_info.pricing_expression.tiered_rates[0]

                    usd_price = tier.unit_price.units + tier.unit_price.nanos / 1e9

                    key = (desc, region)
                    price_map[key] = usd_price

                except:
                    continue

        return price_map

    
    def parse(self, response):
        price_map = self.get_c4_prices()

        tables = response.xpath("//table")

        for table in tables:
            rows = table.xpath(".//tr")[1:]

            for row in rows:
                cols = row.xpath(".//td//text()").getall()
                cols = [c.strip() for c in cols if c.strip()]

                if len(cols) < 3:
                    continue

                machine_type = cols[0].lower()

                
                if not machine_type.startswith("c4-standard"):
                    continue

                vcpu = cols[1]
                memory = cols[2]

                for region in self.regions:
                    yield {
                        "Cloud": "GCP",
                        "Machine Type": machine_type,
                        "vCPU": vcpu,
                        "Memory": memory,
                        "Region": region,
                        "Hourly Price (USD)": price_map.get((machine_type, region))
                    }'''