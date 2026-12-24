## emit benchmark: style_maps_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000_json: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000_json: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                           emit benchmark: style_maps_flow_outer1000_inner1000_json                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  317.09 |  65.99x | 6498.72% |         27.70 |       0.02x |     -98.48% |
| ryml_yaml_ievt_str               |  307.83 |  64.06x | 6306.18% |         28.53 |       0.02x |     -98.44% |
| ryml_yaml_ievt_ostream           |  189.08 |  39.35x | 3834.81% |         46.46 |       0.03x |     -97.46% |
| ryml_yaml_ievt_ofstream          |  167.36 |  34.83x | 3382.90% |         52.48 |       0.03x |     -97.13% |
| ryml_yaml_ievt_file              |  176.08 |  36.64x | 3564.33% |         49.89 |       0.03x |     -97.27% |
| ryml_yaml_ievt_str_file          |  292.93 |  60.96x | 5995.95% |         29.99 |       0.02x |     -98.36% |
| ryml_yaml_tree_str_reserve       |  389.85 |  81.13x | 8013.05% |         22.53 |       0.01x |     -98.77% |
| ryml_yaml_tree_str               |  383.50 |  79.81x | 7880.80% |         22.90 |       0.01x |     -98.75% |
| ryml_yaml_tree_ostream           |  216.00 |  44.95x | 4395.02% |         40.67 |       0.02x |     -97.78% |
| ryml_yaml_tree_ofstream          |  184.63 |  38.42x | 3742.23% |         47.58 |       0.03x |     -97.40% |
| ryml_yaml_tree_file              |  204.36 |  42.53x | 4152.77% |         42.98 |       0.02x |     -97.65% |
| ryml_yaml_tree_str_file          |  373.95 |  77.82x | 7682.05% |         23.49 |       0.01x |     -98.71% |
| ryml_yaml_ievt_nosty_str_reserve |  316.62 |  65.89x | 6488.97% |         27.74 |       0.02x |     -98.48% |
| ryml_yaml_ievt_nosty_str         |  198.46 |  41.30x | 4030.00% |         44.26 |       0.02x |     -97.58% |
| ryml_yaml_ievt_nosty_ostream     |  149.68 |  31.15x | 3015.01% |         58.68 |       0.03x |     -96.79% |
| ryml_yaml_ievt_nosty_ofstream    |  135.04 |  28.10x | 2710.18% |         65.05 |       0.04x |     -96.44% |
| ryml_yaml_ievt_nosty_file        |  138.75 |  28.87x | 2787.47% |         63.31 |       0.03x |     -96.54% |
| ryml_yaml_ievt_nosty_str_file    |  193.82 |  40.34x | 3933.54% |         45.32 |       0.02x |     -97.52% |
| ryml_yaml_tree_nosty_str_reserve |  396.32 |  82.48x | 8147.65% |         22.16 |       0.01x |     -98.79% |
| ryml_yaml_tree_nosty_str         |  215.41 |  44.83x | 4382.88% |         40.78 |       0.02x |     -97.77% |
| ryml_yaml_tree_nosty_ostream     |  140.45 |  29.23x | 2822.90% |         62.54 |       0.03x |     -96.58% |
| ryml_yaml_tree_nosty_ofstream    |  126.22 |  26.27x | 2526.66% |         69.59 |       0.04x |     -96.19% |
| ryml_yaml_tree_nosty_file        |  143.93 |  29.95x | 2895.20% |         61.03 |       0.03x |     -96.66% |
| ryml_yaml_tree_nosty_str_file    |  208.12 |  43.31x | 4231.18% |         42.21 |       0.02x |     -97.69% |
| fyaml_str_reserve                |   14.89 |   3.10x |  209.92% |        589.83 |       0.32x |     -67.73% |
| fyaml_str                        |   14.97 |   3.12x |  211.51% |        586.82 |       0.32x |     -67.90% |
| fyaml_ostream                    |   14.26 |   2.97x |  196.86% |        615.79 |       0.34x |     -66.31% |
| yamlcpp_                         |    4.81 |   1.00x |    0.00% |       1827.99 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

