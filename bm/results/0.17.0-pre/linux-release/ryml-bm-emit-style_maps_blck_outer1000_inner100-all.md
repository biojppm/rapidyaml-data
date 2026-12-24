## emit benchmark: style_maps_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner100: MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner100: CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner100-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_maps_blck_outer1000_inner100                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  360.65 |  50.94x | 4994.31% |          2.71 |       0.02x |     -98.04% |
| ryml_yaml_ievt_str               |  368.21 |  52.01x | 5101.09% |          2.66 |       0.02x |     -98.08% |
| ryml_yaml_ievt_ostream           |  185.90 |  26.26x | 2525.91% |          5.27 |       0.04x |     -96.19% |
| ryml_yaml_ievt_ofstream          |  165.34 |  23.35x | 2235.42% |          5.92 |       0.04x |     -95.72% |
| ryml_yaml_ievt_file              |  190.09 |  26.85x | 2585.10% |          5.15 |       0.04x |     -96.28% |
| ryml_yaml_ievt_str_file          |  358.50 |  50.64x | 4963.94% |          2.73 |       0.02x |     -98.03% |
| ryml_yaml_tree_str_reserve       |  445.60 |  62.94x | 6194.17% |          2.20 |       0.02x |     -98.41% |
| ryml_yaml_tree_str               |  452.41 |  63.90x | 6290.41% |          2.16 |       0.02x |     -98.44% |
| ryml_yaml_tree_ostream           |  200.37 |  28.30x | 2730.30% |          4.89 |       0.04x |     -96.47% |
| ryml_yaml_tree_ofstream          |  177.94 |  25.13x | 2413.44% |          5.50 |       0.04x |     -96.02% |
| ryml_yaml_tree_file              |  212.69 |  30.04x | 2904.27% |          4.60 |       0.03x |     -96.67% |
| ryml_yaml_tree_str_file          |  434.46 |  61.37x | 6036.86% |          2.25 |       0.02x |     -98.37% |
| ryml_yaml_ievt_nosty_str_reserve |  359.39 |  50.77x | 4976.52% |          2.72 |       0.02x |     -98.03% |
| ryml_yaml_ievt_nosty_str         |  243.46 |  34.39x | 3338.94% |          4.02 |       0.03x |     -97.09% |
| ryml_yaml_ievt_nosty_ostream     |  148.65 |  21.00x | 1999.75% |          6.59 |       0.05x |     -95.24% |
| ryml_yaml_ievt_nosty_ofstream    |  132.56 |  18.72x | 1772.49% |          7.39 |       0.05x |     -94.66% |
| ryml_yaml_ievt_nosty_file        |  147.58 |  20.85x | 1984.54% |          6.63 |       0.05x |     -95.20% |
| ryml_yaml_ievt_nosty_str_file    |  238.64 |  33.71x | 3270.82% |          4.10 |       0.03x |     -97.03% |
| ryml_yaml_tree_nosty_str_reserve |  442.25 |  62.47x | 6146.95% |          2.21 |       0.02x |     -98.40% |
| ryml_yaml_tree_nosty_str         |  276.92 |  39.12x | 3811.52% |          3.54 |       0.03x |     -97.44% |
| ryml_yaml_tree_nosty_ostream     |  160.97 |  22.74x | 2173.69% |          6.08 |       0.04x |     -95.60% |
| ryml_yaml_tree_nosty_ofstream    |  146.28 |  20.66x | 1966.23% |          6.69 |       0.05x |     -95.16% |
| ryml_yaml_tree_nosty_file        |  165.08 |  23.32x | 2231.82% |          5.93 |       0.04x |     -95.71% |
| ryml_yaml_tree_nosty_str_file    |  271.75 |  38.38x | 3738.50% |          3.60 |       0.03x |     -97.39% |
| fyaml_str_reserve                |   30.06 |   4.25x |  324.61% |         32.57 |       0.24x |     -76.45% |
| fyaml_str                        |   28.85 |   4.08x |  307.53% |         33.93 |       0.25x |     -75.46% |
| fyaml_ostream                    |   28.02 |   3.96x |  295.75% |         34.94 |       0.25x |     -74.73% |
| yamlcpp_                         |    7.08 |   1.00x |    0.00% |        138.29 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

