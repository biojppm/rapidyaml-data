## emit benchmark: style_seqs_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100_json: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100_json: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                           emit benchmark: style_seqs_flow_outer1000_inner100_json                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  351.09 |  73.02x |  7201.73% |          1.12 |       0.01x |     -98.63% |
| ryml_yaml_ievt_str               |  354.49 |  73.72x |  7272.32% |          1.11 |       0.01x |     -98.64% |
| ryml_yaml_ievt_ostream           |  212.85 |  44.27x |  4326.70% |          1.85 |       0.02x |     -97.74% |
| ryml_yaml_ievt_ofstream          |  183.40 |  38.14x |  3714.25% |          2.14 |       0.03x |     -97.38% |
| ryml_yaml_ievt_file              |  184.48 |  38.37x |  3736.71% |          2.13 |       0.03x |     -97.39% |
| ryml_yaml_ievt_str_file          |  346.51 |  72.06x |  7106.36% |          1.13 |       0.01x |     -98.61% |
| ryml_yaml_tree_str_reserve       |  381.12 |  79.26x |  7826.24% |          1.03 |       0.01x |     -98.74% |
| ryml_yaml_tree_str               |  388.53 |  80.80x |  7980.36% |          1.01 |       0.01x |     -98.76% |
| ryml_yaml_tree_ostream           |  205.59 |  42.76x |  4175.70% |          1.91 |       0.02x |     -97.66% |
| ryml_yaml_tree_ofstream          |  178.44 |  37.11x |  3611.12% |          2.20 |       0.03x |     -97.31% |
| ryml_yaml_tree_file              |  176.56 |  36.72x |  3571.92% |          2.23 |       0.03x |     -97.28% |
| ryml_yaml_tree_str_file          |  368.72 |  76.68x |  7568.42% |          1.07 |       0.01x |     -98.70% |
| ryml_yaml_ievt_nosty_str_reserve |  351.37 |  73.08x |  7207.54% |          1.12 |       0.01x |     -98.63% |
| ryml_yaml_ievt_nosty_str         |  220.59 |  45.88x |  4487.64% |          1.78 |       0.02x |     -97.82% |
| ryml_yaml_ievt_nosty_ostream     |  163.31 |  33.96x |  3296.40% |          2.41 |       0.03x |     -97.06% |
| ryml_yaml_ievt_nosty_ofstream    |  138.20 |  28.74x |  2774.22% |          2.84 |       0.03x |     -96.52% |
| ryml_yaml_ievt_nosty_file        |  138.60 |  28.82x |  2782.44% |          2.84 |       0.03x |     -96.53% |
| ryml_yaml_ievt_nosty_str_file    |  217.33 |  45.20x |  4419.79% |          1.81 |       0.02x |     -97.79% |
| ryml_yaml_tree_nosty_str_reserve |  380.68 |  79.17x |  7816.95% |          1.03 |       0.01x |     -98.74% |
| ryml_yaml_tree_nosty_str         |  179.82 |  37.40x |  3639.68% |          2.19 |       0.03x |     -97.33% |
| ryml_yaml_tree_nosty_ostream     |   92.73 |  19.29x |  1828.54% |          4.24 |       0.05x |     -94.81% |
| ryml_yaml_tree_nosty_ofstream    |   85.51 |  17.78x |  1678.33% |          4.60 |       0.06x |     -94.38% |
| ryml_yaml_tree_nosty_file        |  103.21 |  21.46x |  2046.49% |          3.81 |       0.05x |     -95.34% |
| ryml_yaml_tree_nosty_str_file    |  174.27 |  36.24x |  3524.33% |          2.26 |       0.03x |     -97.24% |
| ryml_json_ievt_str_reserve       |   70.84 |  14.73x |  1373.33% |          5.55 |       0.07x |     -93.21% |
| ryml_json_ievt_str               |   70.36 |  14.63x |  1363.35% |          5.59 |       0.07x |     -93.17% |
| ryml_json_ievt_ostream           |   59.66 |  12.41x |  1140.84% |          6.59 |       0.08x |     -91.94% |
| ryml_json_ievt_ofstream          |   56.78 |  11.81x |  1080.96% |          6.92 |       0.08x |     -91.53% |
| ryml_json_ievt_file              |   60.10 |  12.50x |  1149.93% |          6.54 |       0.08x |     -92.00% |
| ryml_json_ievt_str_file          |   69.87 |  14.53x |  1353.15% |          5.62 |       0.07x |     -93.12% |
| ryml_json_tree_str_reserve       |   75.99 |  15.80x |  1480.47% |          5.17 |       0.06x |     -93.67% |
| ryml_json_tree_str               |   75.68 |  15.74x |  1473.84% |          5.19 |       0.06x |     -93.65% |
| ryml_json_tree_ostream           |   62.75 |  13.05x |  1204.93% |          6.26 |       0.08x |     -92.34% |
| ryml_json_tree_ofstream          |   61.68 |  12.83x |  1182.78% |          6.37 |       0.08x |     -92.20% |
| ryml_json_tree_file              |   64.80 |  13.48x |  1247.58% |          6.07 |       0.07x |     -92.58% |
| ryml_json_tree_str_file          |   74.79 |  15.56x |  1455.52% |          5.25 |       0.06x |     -93.57% |
| ryml_json_ievt_nosty_str_reserve |   70.96 |  14.76x |  1375.75% |          5.54 |       0.07x |     -93.22% |
| ryml_json_ievt_nosty_str         |   70.51 |  14.66x |  1366.41% |          5.57 |       0.07x |     -93.18% |
| ryml_json_ievt_nosty_ostream     |   59.51 |  12.38x |  1137.70% |          6.60 |       0.08x |     -91.92% |
| ryml_json_ievt_nosty_ofstream    |   56.85 |  11.82x |  1082.38% |          6.91 |       0.08x |     -91.54% |
| ryml_json_ievt_nosty_file        |   60.11 |  12.50x |  1150.15% |          6.54 |       0.08x |     -92.00% |
| ryml_json_ievt_nosty_str_file    |   69.91 |  14.54x |  1353.85% |          5.62 |       0.07x |     -93.12% |
| ryml_json_tree_nosty_str_reserve |   75.79 |  15.76x |  1476.25% |          5.19 |       0.06x |     -93.66% |
| ryml_json_tree_nosty_str         |   75.70 |  15.74x |  1474.31% |          5.19 |       0.06x |     -93.65% |
| ryml_json_tree_nosty_ostream     |   62.92 |  13.08x |  1208.45% |          6.25 |       0.08x |     -92.36% |
| ryml_json_tree_nosty_ofstream    |   61.67 |  12.82x |  1182.46% |          6.37 |       0.08x |     -92.20% |
| ryml_json_tree_nosty_file        |   65.24 |  13.57x |  1256.85% |          6.02 |       0.07x |     -92.63% |
| ryml_json_tree_nosty_str_file    |   74.82 |  15.56x |  1456.00% |          5.25 |       0.06x |     -93.57% |
| fyaml_str_reserve                |   36.47 |   7.59x |   658.50% |         10.78 |       0.13x |     -86.82% |
| fyaml_str                        |   36.37 |   7.56x |   656.32% |         10.81 |       0.13x |     -86.78% |
| fyaml_ostream                    |   29.57 |   6.15x |   515.05% |         13.29 |       0.16x |     -83.74% |
| yamlcpp_                         |    4.81 |   1.00x |     0.00% |         81.73 |       1.00x |       0.00% |
| rapidjson_                       |  528.33 | 109.88x | 10887.64% |          0.74 |       0.01x |     -99.09% |
| jsoncpp_                         |   43.80 |   9.11x |   811.02% |          8.97 |       0.11x |     -89.02% |
| nlohmann_                        |  233.07 |  48.47x |  4747.29% |          1.69 |       0.02x |     -97.94% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

