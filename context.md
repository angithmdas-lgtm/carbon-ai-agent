# Dashboard Context: Sustainability & Carbon Footprint Tracker

## Dataset
Shipment-level data (GLEC Framework v3 methodology) split across these tables:

**Shipments** (main fact table): Shipment_ID, Date, Month, Quarter, Supplier_ID,
Supplier_Name, Origin_City, Origin_Country, Destination_City, Destination_Country,
Transport_Mode, Carrier, Distance_km, Weight_Tonnes, Order_Units, Product_Category,
Shipment_Cost_EUR, Emission_Factor, CO2e_Tonnes, CO2e_per_Unit_kg, Cost_per_Tonne_CO2e

**Emission_Factors**: Transport_Mode, kg_CO2e_per_tonne_km, Source, Notes

**Suppliers**: supplier reference table

**DateTable**: standard calendar table (Year, Quarter, Month, Day) for time
intelligence

## Key Measures (DAX)
- Total CO2e (t) = SUM(Shipments[CO2e_Tonnes])
  → "Total carbon emissions, in tonnes of CO2 equivalent, across all shipments in the current filter context."
- Total Shipments = COUNTROWS(Shipments)
  → "Count of shipments in the current filter context."
- Avg CO2e per Shipment = DIVIDE([Total CO2e (t)], [Total Shipments])
  → "Average emissions per shipment, in tonnes CO2e."
- Total Distance (km) = SUM(Shipments[Distance_km])
  → "Total distance traveled across all shipments, in kilometers."
- CO2e per km = DIVIDE([Total CO2e (t)], [Total Distance (km)])
  → "Emissions efficiency: tonnes of CO2e generated per kilometer traveled."
- Total Shipment Cost (EUR) = SUM(Shipments[Shipment_Cost_EUR])
  → "Total shipping cost across all shipments, in euros."
- % CO2e from Air Freight = DIVIDE(CALCULATE([Total CO2e (t)], Shipments[Transport_Mode] = "Air"), [Total CO2e (t)])
  → "Share of total emissions that come specifically from air freight shipments."

## Pages
1. Executive Overview — headline KPIs (Total CO2e, Total Shipments, Total Cost) and trend over time
2. Key Influencers — what drives emissions up/down across suppliers, modes, routes
3. Transportation Deep Dive — breakdown by Transport_Mode and Carrier, using CO2e per km and % CO2e from Air Freight
4. Supplier Sourcing — supplier-level emissions and cost patterns (Supplier_Name, Supplier_ID)

## Notes
- What-if modal shift slider simulates re-routing shipments between transport
  modes (e.g. Air → Sea/Rail) and recalculates projected CO2e using
  Emission_Factors; currently partially wired up.
- Emission factors (kg CO2e per tonne-km) are stored per transport mode in the
  Emission_Factors table and referenced via GLEC Framework v3 methodology.