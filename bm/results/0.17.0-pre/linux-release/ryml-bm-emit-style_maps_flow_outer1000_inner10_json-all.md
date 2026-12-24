## emit benchmark: style_maps_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10_json: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10_json: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                            emit benchmark: style_maps_flow_outer1000_inner10_json                           |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  256.82 |  45.79x | 4479.15% |          0.28 |       0.02x |     -97.82% |
| ryml_yaml_ievt_str               |  256.65 |  45.76x | 4476.02% |          0.28 |       0.02x |     -97.81% |
| ryml_yaml_ievt_ostream           |  149.33 |  26.63x | 2562.63% |          0.49 |       0.04x |     -96.24% |
| ryml_yaml_ievt_ofstream          |  133.46 |  23.80x | 2279.64% |          0.55 |       0.04x |     -95.80% |
| ryml_yaml_ievt_file              |  141.24 |  25.18x | 2418.23% |          0.52 |       0.04x |     -96.03% |
| ryml_yaml_ievt_str_file          |  254.54 |  45.39x | 4438.53% |          0.29 |       0.02x |     -97.80% |
| ryml_yaml_tree_str_reserve       |  342.73 |  61.11x | 6010.85% |          0.21 |       0.02x |     -98.36% |
| ryml_yaml_tree_str               |  347.32 |  61.93x | 6092.75% |          0.21 |       0.02x |     -98.39% |
| ryml_yaml_tree_ostream           |  168.26 |  30.00x | 2900.07% |          0.43 |       0.03x |     -96.67% |
| ryml_yaml_tree_ofstream          |  148.78 |  26.53x | 2552.79% |          0.49 |       0.04x |     -96.23% |
| ryml_yaml_tree_file              |  164.47 |  29.32x | 2832.45% |          0.44 |       0.03x |     -96.59% |
| ryml_yaml_tree_str_file          |  336.20 |  59.94x | 5894.41% |          0.22 |       0.02x |     -98.33% |
| ryml_yaml_ievt_nosty_str_reserve |  255.79 |  45.61x | 4460.70% |          0.29 |       0.02x |     -97.81% |
| ryml_yaml_ievt_nosty_str         |  184.60 |  32.91x | 3191.37% |          0.39 |       0.03x |     -96.96% |
| ryml_yaml_ievt_nosty_ostream     |  123.66 |  22.05x | 2104.82% |          0.59 |       0.05x |     -95.46% |
| ryml_yaml_ievt_nosty_ofstream    |  112.33 |  20.03x | 1902.91% |          0.65 |       0.05x |     -95.01% |
| ryml_yaml_ievt_nosty_file        |  117.35 |  20.92x | 1992.34% |          0.62 |       0.05x |     -95.22% |
| ryml_yaml_ievt_nosty_str_file    |  182.29 |  32.50x | 3150.20% |          0.40 |       0.03x |     -96.92% |
| ryml_yaml_tree_nosty_str_reserve |  343.48 |  61.24x | 6024.33% |          0.21 |       0.02x |     -98.37% |
| ryml_yaml_tree_nosty_str         |  203.40 |  36.27x | 3526.70% |          0.36 |       0.03x |     -97.24% |
| ryml_yaml_tree_nosty_ostream     |  118.42 |  21.12x | 2011.52% |          0.62 |       0.05x |     -95.26% |
| ryml_yaml_tree_nosty_ofstream    |  108.23 |  19.30x | 1829.82% |          0.67 |       0.05x |     -94.82% |
| ryml_yaml_tree_nosty_file        |  122.98 |  21.93x | 2092.66% |          0.59 |       0.05x |     -95.44% |
| ryml_yaml_tree_nosty_str_file    |  199.52 |  35.57x | 3457.39% |          0.37 |       0.03x |     -97.19% |
| fyaml_str_reserve                |   38.40 |   6.85x |  584.71% |          1.90 |       0.15x |     -85.40% |
| fyaml_str                        |   38.42 |   6.85x |  585.02% |          1.90 |       0.15x |     -85.40% |
| fyaml_ostream                    |   31.70 |   5.65x |  465.13% |          2.30 |       0.18x |     -82.30% |
| yamlcpp_                         |    5.61 |   1.00x |    0.00% |         13.00 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

