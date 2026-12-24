## emit benchmark: style_seqs_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10_json: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10_json: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                            emit benchmark: style_seqs_flow_outer1000_inner10_json                           |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  315.78 |  61.65x | 6065.35% |          0.14 |       0.02x |     -98.38% |
| ryml_yaml_ievt_str               |  315.60 |  61.62x | 6061.91% |          0.14 |       0.02x |     -98.38% |
| ryml_yaml_ievt_ostream           |  188.77 |  36.86x | 3585.62% |          0.23 |       0.03x |     -97.29% |
| ryml_yaml_ievt_ofstream          |  165.35 |  32.28x | 3128.26% |          0.26 |       0.03x |     -96.90% |
| ryml_yaml_ievt_file              |  172.26 |  33.63x | 3263.18% |          0.25 |       0.03x |     -97.03% |
| ryml_yaml_ievt_str_file          |  308.22 |  60.18x | 5917.81% |          0.14 |       0.02x |     -98.34% |
| ryml_yaml_tree_str_reserve       |  336.42 |  65.68x | 6468.35% |          0.13 |       0.02x |     -98.48% |
| ryml_yaml_tree_str               |  341.28 |  66.63x | 6563.15% |          0.13 |       0.02x |     -98.50% |
| ryml_yaml_tree_ostream           |  178.97 |  34.94x | 3394.17% |          0.24 |       0.03x |     -97.14% |
| ryml_yaml_tree_ofstream          |  157.14 |  30.68x | 2968.11% |          0.27 |       0.03x |     -96.74% |
| ryml_yaml_tree_file              |  166.66 |  32.54x | 3153.97% |          0.26 |       0.03x |     -96.93% |
| ryml_yaml_tree_str_file          |  329.44 |  64.32x | 6332.08% |          0.13 |       0.02x |     -98.45% |
| ryml_yaml_ievt_nosty_str_reserve |  314.48 |  61.40x | 6040.08% |          0.14 |       0.02x |     -98.37% |
| ryml_yaml_ievt_nosty_str         |  211.81 |  41.35x | 4035.49% |          0.20 |       0.02x |     -97.58% |
| ryml_yaml_ievt_nosty_ostream     |  151.57 |  29.59x | 2859.23% |          0.28 |       0.03x |     -96.62% |
| ryml_yaml_ievt_nosty_ofstream    |  130.88 |  25.55x | 2455.42% |          0.33 |       0.04x |     -96.09% |
| ryml_yaml_ievt_nosty_file        |  135.71 |  26.50x | 2549.66% |          0.32 |       0.04x |     -96.23% |
| ryml_yaml_ievt_nosty_str_file    |  208.76 |  40.76x | 3975.91% |          0.21 |       0.02x |     -97.55% |
| ryml_yaml_tree_nosty_str_reserve |  338.97 |  66.18x | 6518.24% |          0.13 |       0.02x |     -98.49% |
| ryml_yaml_tree_nosty_str         |  170.21 |  33.23x | 3223.27% |          0.25 |       0.03x |     -96.99% |
| ryml_yaml_tree_nosty_ostream     |   94.61 |  18.47x | 1747.21% |          0.45 |       0.05x |     -94.59% |
| ryml_yaml_tree_nosty_ofstream    |   85.03 |  16.60x | 1560.09% |          0.50 |       0.06x |     -93.98% |
| ryml_yaml_tree_nosty_file        |  103.20 |  20.15x | 1914.99% |          0.42 |       0.05x |     -95.04% |
| ryml_yaml_tree_nosty_str_file    |  168.95 |  32.99x | 3198.60% |          0.25 |       0.03x |     -96.97% |
| ryml_json_ievt_str_reserve       |   71.75 |  14.01x | 1300.81% |          0.60 |       0.07x |     -92.86% |
| ryml_json_ievt_str               |   71.47 |  13.95x | 1295.41% |          0.60 |       0.07x |     -92.83% |
| ryml_json_ievt_ostream           |   59.85 |  11.69x | 1068.55% |          0.72 |       0.09x |     -91.44% |
| ryml_json_ievt_ofstream          |   56.83 |  11.10x | 1009.65% |          0.75 |       0.09x |     -90.99% |
| ryml_json_ievt_file              |   60.49 |  11.81x | 1081.02% |          0.71 |       0.08x |     -91.53% |
| ryml_json_ievt_str_file          |   71.04 |  13.87x | 1287.00% |          0.60 |       0.07x |     -92.79% |
| ryml_json_tree_str_reserve       |   78.04 |  15.24x | 1423.69% |          0.55 |       0.07x |     -93.44% |
| ryml_json_tree_str               |   78.52 |  15.33x | 1433.10% |          0.55 |       0.07x |     -93.48% |
| ryml_json_tree_ostream           |   63.02 |  12.30x | 1130.45% |          0.68 |       0.08x |     -91.87% |
| ryml_json_tree_ofstream          |   61.58 |  12.02x | 1102.37% |          0.70 |       0.08x |     -91.68% |
| ryml_json_tree_file              |   65.43 |  12.78x | 1177.55% |          0.66 |       0.08x |     -92.17% |
| ryml_json_tree_str_file          |   77.36 |  15.10x | 1410.43% |          0.55 |       0.07x |     -93.38% |
| ryml_json_ievt_nosty_str_reserve |   71.95 |  14.05x | 1304.83% |          0.60 |       0.07x |     -92.88% |
| ryml_json_ievt_nosty_str         |   71.72 |  14.00x | 1300.20% |          0.60 |       0.07x |     -92.86% |
| ryml_json_ievt_nosty_ostream     |   59.83 |  11.68x | 1068.13% |          0.72 |       0.09x |     -91.44% |
| ryml_json_ievt_nosty_ofstream    |   56.83 |  11.10x | 1009.50% |          0.75 |       0.09x |     -90.99% |
| ryml_json_ievt_nosty_file        |   60.50 |  11.81x | 1081.30% |          0.71 |       0.08x |     -91.53% |
| ryml_json_ievt_nosty_str_file    |   70.96 |  13.85x | 1285.44% |          0.60 |       0.07x |     -92.78% |
| ryml_json_tree_nosty_str_reserve |   78.12 |  15.25x | 1425.23% |          0.55 |       0.07x |     -93.44% |
| ryml_json_tree_nosty_str         |   78.35 |  15.30x | 1429.77% |          0.55 |       0.07x |     -93.46% |
| ryml_json_tree_nosty_ostream     |   63.76 |  12.45x | 1144.85% |          0.67 |       0.08x |     -91.97% |
| ryml_json_tree_nosty_ofstream    |   62.01 |  12.11x | 1110.77% |          0.69 |       0.08x |     -91.74% |
| ryml_json_tree_nosty_file        |   65.63 |  12.81x | 1181.32% |          0.65 |       0.08x |     -92.20% |
| ryml_json_tree_nosty_str_file    |   76.62 |  14.96x | 1395.93% |          0.56 |       0.07x |     -93.32% |
| fyaml_str_reserve                |   37.56 |   7.33x |  633.39% |          1.14 |       0.14x |     -86.36% |
| fyaml_str                        |   37.68 |   7.36x |  635.66% |          1.14 |       0.14x |     -86.41% |
| fyaml_ostream                    |   30.95 |   6.04x |  504.24% |          1.39 |       0.17x |     -83.45% |
| yamlcpp_                         |    5.12 |   1.00x |    0.00% |          8.38 |       1.00x |       0.00% |
| rapidjson_                       |  516.59 | 100.86x | 9986.08% |          0.08 |       0.01x |     -99.01% |
| jsoncpp_                         |   47.90 |   9.35x |  835.20% |          0.90 |       0.11x |     -89.31% |
| nlohmann_                        |  224.13 |  43.76x | 4276.08% |          0.19 |       0.02x |     -97.71% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

