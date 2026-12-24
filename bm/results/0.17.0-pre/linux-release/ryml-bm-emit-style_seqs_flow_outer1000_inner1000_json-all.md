## emit benchmark: style_seqs_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                           emit benchmark: style_seqs_flow_outer1000_inner1000_json                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  353.92 |  82.15x |  8115.25% |         11.00 |       0.01x |     -98.78% |
| ryml_yaml_ievt_str               |  351.78 |  81.66x |  8065.50% |         11.07 |       0.01x |     -98.78% |
| ryml_yaml_ievt_ostream           |  217.22 |  50.42x |  4942.23% |         17.93 |       0.02x |     -98.02% |
| ryml_yaml_ievt_ofstream          |  182.49 |  42.36x |  4136.09% |         21.34 |       0.02x |     -97.64% |
| ryml_yaml_ievt_file              |  184.79 |  42.89x |  4189.41% |         21.07 |       0.02x |     -97.67% |
| ryml_yaml_ievt_str_file          |  340.16 |  78.96x |  7795.92% |         11.45 |       0.01x |     -98.73% |
| ryml_yaml_tree_str_reserve       |  275.42 |  63.93x |  6293.02% |         14.14 |       0.02x |     -98.44% |
| ryml_yaml_tree_str               |  272.52 |  63.26x |  6225.74% |         14.29 |       0.02x |     -98.42% |
| ryml_yaml_tree_ostream           |  177.91 |  41.30x |  4029.57% |         21.89 |       0.02x |     -97.58% |
| ryml_yaml_tree_ofstream          |  156.21 |  36.26x |  3525.88% |         24.93 |       0.03x |     -97.24% |
| ryml_yaml_tree_file              |  158.88 |  36.88x |  3587.85% |         24.51 |       0.03x |     -97.29% |
| ryml_yaml_tree_str_file          |  264.17 |  61.32x |  6031.91% |         14.74 |       0.02x |     -98.37% |
| ryml_yaml_ievt_nosty_str_reserve |  353.39 |  82.03x |  8102.88% |         11.02 |       0.01x |     -98.78% |
| ryml_yaml_ievt_nosty_str         |  216.90 |  50.35x |  4934.74% |         17.95 |       0.02x |     -98.01% |
| ryml_yaml_ievt_nosty_ostream     |  163.57 |  37.97x |  3696.89% |         23.81 |       0.03x |     -97.37% |
| ryml_yaml_ievt_nosty_ofstream    |  138.49 |  32.15x |  3114.68% |         28.12 |       0.03x |     -96.89% |
| ryml_yaml_ievt_nosty_file        |  137.76 |  31.98x |  3097.66% |         28.27 |       0.03x |     -96.87% |
| ryml_yaml_ievt_nosty_str_file    |  212.48 |  49.32x |  4832.19% |         18.33 |       0.02x |     -97.97% |
| ryml_yaml_tree_nosty_str_reserve |  276.52 |  64.19x |  6318.73% |         14.08 |       0.02x |     -98.44% |
| ryml_yaml_tree_nosty_str         |  154.73 |  35.92x |  3491.63% |         25.17 |       0.03x |     -97.22% |
| ryml_yaml_tree_nosty_ostream     |   89.70 |  20.82x |  1982.14% |         43.41 |       0.05x |     -95.20% |
| ryml_yaml_tree_nosty_ofstream    |   82.27 |  19.10x |  1809.58% |         47.33 |       0.05x |     -94.76% |
| ryml_yaml_tree_nosty_file        |   96.07 |  22.30x |  2129.90% |         40.53 |       0.04x |     -95.52% |
| ryml_yaml_tree_nosty_str_file    |  148.77 |  34.53x |  3353.33% |         26.17 |       0.03x |     -97.10% |
| ryml_json_ievt_str_reserve       |   70.72 |  16.41x |  1541.47% |         55.07 |       0.06x |     -93.91% |
| ryml_json_ievt_str               |   65.24 |  15.14x |  1414.45% |         59.68 |       0.07x |     -93.40% |
| ryml_json_ievt_ostream           |   59.08 |  13.71x |  1271.45% |         65.91 |       0.07x |     -92.71% |
| ryml_json_ievt_ofstream          |   56.04 |  13.01x |  1200.80% |         69.49 |       0.08x |     -92.31% |
| ryml_json_ievt_file              |   59.52 |  13.81x |  1281.49% |         65.43 |       0.07x |     -92.76% |
| ryml_json_ievt_str_file          |   64.61 |  15.00x |  1399.65% |         60.27 |       0.07x |     -93.33% |
| ryml_json_tree_str_reserve       |   74.18 |  17.22x |  1621.95% |         52.49 |       0.06x |     -94.19% |
| ryml_json_tree_str               |   69.17 |  16.05x |  1505.47% |         56.30 |       0.06x |     -93.77% |
| ryml_json_tree_ostream           |   61.51 |  14.28x |  1327.77% |         63.31 |       0.07x |     -93.00% |
| ryml_json_tree_ofstream          |   59.38 |  13.78x |  1278.24% |         65.58 |       0.07x |     -92.74% |
| ryml_json_tree_file              |   63.62 |  14.77x |  1376.66% |         61.21 |       0.07x |     -93.23% |
| ryml_json_tree_str_file          |   68.46 |  15.89x |  1489.22% |         56.88 |       0.06x |     -93.71% |
| ryml_json_ievt_nosty_str_reserve |   70.88 |  16.45x |  1545.32% |         54.94 |       0.06x |     -93.92% |
| ryml_json_ievt_nosty_str         |   65.11 |  15.11x |  1411.41% |         59.80 |       0.07x |     -93.38% |
| ryml_json_ievt_nosty_ostream     |   59.23 |  13.75x |  1274.75% |         65.75 |       0.07x |     -92.73% |
| ryml_json_ievt_nosty_ofstream    |   56.03 |  13.01x |  1200.57% |         69.50 |       0.08x |     -92.31% |
| ryml_json_ievt_nosty_file        |   59.46 |  13.80x |  1280.08% |         65.49 |       0.07x |     -92.75% |
| ryml_json_ievt_nosty_str_file    |   64.53 |  14.98x |  1397.89% |         60.34 |       0.07x |     -93.32% |
| ryml_json_tree_nosty_str_reserve |   74.32 |  17.25x |  1625.04% |         52.40 |       0.06x |     -94.20% |
| ryml_json_tree_nosty_str         |   68.91 |  16.00x |  1499.60% |         56.51 |       0.06x |     -93.75% |
| ryml_json_tree_nosty_ostream     |   61.60 |  14.30x |  1329.78% |         63.22 |       0.07x |     -93.01% |
| ryml_json_tree_nosty_ofstream    |   59.46 |  13.80x |  1280.22% |         65.49 |       0.07x |     -92.75% |
| ryml_json_tree_nosty_file        |   63.44 |  14.73x |  1372.62% |         61.38 |       0.07x |     -93.21% |
| ryml_json_tree_nosty_str_file    |   68.43 |  15.88x |  1488.30% |         56.91 |       0.06x |     -93.70% |
| fyaml_str_reserve                |   21.04 |   4.88x |   388.47% |        185.04 |       0.20x |     -79.53% |
| fyaml_str                        |   21.15 |   4.91x |   390.84% |        184.15 |       0.20x |     -79.63% |
| fyaml_ostream                    |   18.95 |   4.40x |   339.78% |        205.53 |       0.23x |     -77.26% |
| yamlcpp_                         |    4.31 |   1.00x |     0.00% |        903.88 |       1.00x |       0.00% |
| rapidjson_                       |  499.06 | 115.84x | 11484.23% |          7.80 |       0.01x |     -99.14% |
| jsoncpp_                         |   37.73 |   8.76x |   775.89% |        103.20 |       0.11x |     -88.58% |
| nlohmann_                        |  232.40 |  53.95x |  5294.61% |         16.76 |       0.02x |     -98.15% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

