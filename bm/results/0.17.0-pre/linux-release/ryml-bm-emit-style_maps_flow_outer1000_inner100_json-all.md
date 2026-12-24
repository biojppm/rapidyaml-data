## emit benchmark: style_maps_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100_json: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100_json: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                           emit benchmark: style_maps_flow_outer1000_inner100_json                           |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  284.69 |  58.52x | 5751.99% |          2.75 |       0.02x |     -98.29% |
| ryml_yaml_ievt_str               |  280.46 |  57.65x | 5664.97% |          2.79 |       0.02x |     -98.27% |
| ryml_yaml_ievt_ostream           |  170.93 |  35.14x | 3413.61% |          4.58 |       0.03x |     -97.15% |
| ryml_yaml_ievt_ofstream          |  150.42 |  30.92x | 2991.94% |          5.21 |       0.03x |     -96.77% |
| ryml_yaml_ievt_file              |  159.69 |  32.82x | 3182.42% |          4.90 |       0.03x |     -96.95% |
| ryml_yaml_ievt_str_file          |  277.60 |  57.06x | 5606.28% |          2.82 |       0.02x |     -98.25% |
| ryml_yaml_tree_str_reserve       |  395.52 |  81.30x | 8030.17% |          1.98 |       0.01x |     -98.77% |
| ryml_yaml_tree_str               |  401.97 |  82.63x | 8162.61% |          1.95 |       0.01x |     -98.79% |
| ryml_yaml_tree_ostream           |  197.40 |  40.58x | 3957.66% |          3.97 |       0.02x |     -97.54% |
| ryml_yaml_tree_ofstream          |  172.16 |  35.39x | 3438.89% |          4.55 |       0.03x |     -97.17% |
| ryml_yaml_tree_file              |  187.12 |  38.46x | 3746.30% |          4.18 |       0.03x |     -97.40% |
| ryml_yaml_tree_str_file          |  386.93 |  79.54x | 7853.54% |          2.02 |       0.01x |     -98.74% |
| ryml_yaml_ievt_nosty_str_reserve |  281.40 |  57.84x | 5684.27% |          2.78 |       0.02x |     -98.27% |
| ryml_yaml_ievt_nosty_str         |  199.50 |  41.01x | 4000.74% |          3.92 |       0.02x |     -97.56% |
| ryml_yaml_ievt_nosty_ostream     |  137.95 |  28.36x | 2735.63% |          5.68 |       0.04x |     -96.47% |
| ryml_yaml_ievt_nosty_ofstream    |  124.66 |  25.62x | 2462.40% |          6.28 |       0.04x |     -96.10% |
| ryml_yaml_ievt_nosty_file        |  130.03 |  26.73x | 2572.88% |          6.02 |       0.04x |     -96.26% |
| ryml_yaml_ievt_nosty_str_file    |  197.38 |  40.57x | 3957.32% |          3.97 |       0.02x |     -97.54% |
| ryml_yaml_tree_nosty_str_reserve |  394.27 |  81.04x | 8004.35% |          1.99 |       0.01x |     -98.77% |
| ryml_yaml_tree_nosty_str         |  224.28 |  46.10x | 4510.18% |          3.49 |       0.02x |     -97.83% |
| ryml_yaml_tree_nosty_ostream     |  128.96 |  26.51x | 2550.83% |          6.07 |       0.04x |     -96.23% |
| ryml_yaml_tree_nosty_ofstream    |  117.54 |  24.16x | 2316.02% |          6.66 |       0.04x |     -95.86% |
| ryml_yaml_tree_nosty_file        |  132.22 |  27.18x | 2617.84% |          5.92 |       0.04x |     -96.32% |
| ryml_yaml_tree_nosty_str_file    |  217.67 |  44.74x | 4374.30% |          3.60 |       0.02x |     -97.77% |
| fyaml_str_reserve                |   28.98 |   5.96x |  495.61% |         27.02 |       0.17x |     -83.21% |
| fyaml_str                        |   29.22 |   6.01x |  500.58% |         26.80 |       0.17x |     -83.35% |
| fyaml_ostream                    |   25.49 |   5.24x |  423.93% |         30.72 |       0.19x |     -80.91% |
| yamlcpp_                         |    4.86 |   1.00x |    0.00% |        160.95 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

