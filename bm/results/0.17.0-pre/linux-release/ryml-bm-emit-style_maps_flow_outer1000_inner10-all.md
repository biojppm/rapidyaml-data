## emit benchmark: style_maps_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_maps_flow_outer1000_inner10                              |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  256.43 |  44.20x | 4320.22% |          0.28 |       0.02x |     -97.74% |
| ryml_yaml_ievt_str               |  257.93 |  44.46x | 4346.14% |          0.28 |       0.02x |     -97.75% |
| ryml_yaml_ievt_ostream           |  149.99 |  25.85x | 2485.44% |          0.49 |       0.04x |     -96.13% |
| ryml_yaml_ievt_ofstream          |  134.62 |  23.21x | 2220.58% |          0.54 |       0.04x |     -95.69% |
| ryml_yaml_ievt_file              |  141.83 |  24.45x | 2344.85% |          0.51 |       0.04x |     -95.91% |
| ryml_yaml_ievt_str_file          |  256.06 |  44.14x | 4313.79% |          0.28 |       0.02x |     -97.73% |
| ryml_yaml_tree_str_reserve       |  339.62 |  58.54x | 5754.29% |          0.21 |       0.02x |     -98.29% |
| ryml_yaml_tree_str               |  343.65 |  59.24x | 5823.63% |          0.21 |       0.02x |     -98.31% |
| ryml_yaml_tree_ostream           |  171.32 |  29.53x | 2853.12% |          0.43 |       0.03x |     -96.61% |
| ryml_yaml_tree_ofstream          |  150.88 |  26.01x | 2500.79% |          0.48 |       0.04x |     -96.16% |
| ryml_yaml_tree_file              |  165.10 |  28.46x | 2745.85% |          0.44 |       0.04x |     -96.49% |
| ryml_yaml_tree_str_file          |  334.71 |  57.70x | 5669.60% |          0.22 |       0.02x |     -98.27% |
| ryml_yaml_ievt_nosty_str_reserve |  256.39 |  44.20x | 4319.61% |          0.28 |       0.02x |     -97.74% |
| ryml_yaml_ievt_nosty_str         |  185.10 |  31.91x | 3090.60% |          0.39 |       0.03x |     -96.87% |
| ryml_yaml_ievt_nosty_ostream     |  124.65 |  21.49x | 2048.61% |          0.58 |       0.05x |     -95.35% |
| ryml_yaml_ievt_nosty_ofstream    |  113.52 |  19.57x | 1856.81% |          0.64 |       0.05x |     -94.89% |
| ryml_yaml_ievt_nosty_file        |  117.53 |  20.26x | 1925.87% |          0.62 |       0.05x |     -95.06% |
| ryml_yaml_ievt_nosty_str_file    |  183.42 |  31.62x | 3061.64% |          0.40 |       0.03x |     -96.84% |
| ryml_yaml_tree_nosty_str_reserve |  340.58 |  58.71x | 5770.73% |          0.21 |       0.02x |     -98.30% |
| ryml_yaml_tree_nosty_str         |  203.95 |  35.16x | 3415.57% |          0.36 |       0.03x |     -97.16% |
| ryml_yaml_tree_nosty_ostream     |  118.58 |  20.44x | 1944.08% |          0.61 |       0.05x |     -95.11% |
| ryml_yaml_tree_nosty_ofstream    |  108.12 |  18.64x | 1763.72% |          0.67 |       0.05x |     -94.63% |
| ryml_yaml_tree_nosty_file        |  122.75 |  21.16x | 2015.92% |          0.59 |       0.05x |     -95.27% |
| ryml_yaml_tree_nosty_str_file    |  197.80 |  34.10x | 3309.53% |          0.37 |       0.03x |     -97.07% |
| fyaml_str_reserve                |   38.24 |   6.59x |  559.23% |          1.91 |       0.15x |     -84.83% |
| fyaml_str                        |   38.20 |   6.58x |  558.42% |          1.91 |       0.15x |     -84.81% |
| fyaml_ostream                    |   31.76 |   5.47x |  447.41% |          2.30 |       0.18x |     -81.73% |
| yamlcpp_                         |    5.80 |   1.00x |    0.00% |         12.57 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

