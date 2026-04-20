import geopandas as gpd
import matplotlib.pyplot as plt

# Charger la zone
gdf = gpd.read_file("data/zones/zone_etude.geojson")

print("=== INFO ZONE D'ÉTUDE ===")
print(f"Nombre de parcelles : {len(gdf)}")
print(f"CRS : {gdf.crs}")
print(f"Superficie approx : {gdf.geometry.area.sum() * 111 * 111:.1f} km²")
print(gdf)

# Visualiser
fig, ax = plt.subplots(figsize=(8, 6))
gdf.plot(ax=ax, color='lightgreen', edgecolor='black', alpha=0.7)
ax.set_title("Zone d'étude - Gharb, Maroc")
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
plt.tight_layout()
plt.savefig("data/zones/zone_etude.png")
plt.show()
print("Carte sauvegardée !")

