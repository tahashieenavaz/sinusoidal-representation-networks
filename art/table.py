import pandas

category = "rabbit"
content = "loss"
data = pandas.read_csv(f"{category}/metadata.csv")
dimensions = [4, 8, 16, 32, 64, 128, 256, 512]  
print("<table>")
print("""\t<thead>
\t\t<tr>
\t\t\t<th>Dimension ↓ / Depth →</th>
\t\t\t<th>1</th>
\t\t\t<th>2</th>
\t\t\t<th>3</th>
\t\t\t<th>4</th>
\t\t\t<th>5</th>
\t\t\t<th>6</th>
\t\t\t<th>7</th>
\t\t\t<th>8</th>
\t\t\t<th>9</th>
\t\t\t<th>10</th>
\t\t</tr>
\t</thead>
\t<tbody>""")

for dim in dimensions:
    dim_data = data[data["dimension"] == dim].sort_values("depth")
    print("\t\t<tr>")
    print(f"\t\t\t<th>{dim}</th>")
    for i in range(len(dim_data)):
        filename = dim_data.iloc[i]["filename"]
        loss = float(dim_data.iloc[i]["loss"])
        if content == "image":
            print(f'\t\t\t<td><img src="./art/{category}/webp/{filename}.webp" /></td>')
        else:
            print(f'\t\t\t<td>{loss:.15f}</td>')

    print("\t\t</tr>")

print("\t</tbody>")
print("</table>")
