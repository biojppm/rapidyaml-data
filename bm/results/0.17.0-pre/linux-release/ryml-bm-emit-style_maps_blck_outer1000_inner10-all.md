## emit benchmark: style_maps_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner10: MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner10: CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner10-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_maps_blck_outer1000_inner10                              |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  313.15 |  40.37x | 3937.03% |          0.28 |       0.02x |     -97.52% |
| ryml_yaml_ievt_str               |  319.17 |  41.15x | 4014.75% |          0.28 |       0.02x |     -97.57% |
| ryml_yaml_ievt_ostream           |  165.16 |  21.29x | 2029.19% |          0.54 |       0.05x |     -95.30% |
| ryml_yaml_ievt_ofstream          |  148.00 |  19.08x | 1807.98% |          0.60 |       0.05x |     -94.76% |
| ryml_yaml_ievt_file              |  167.11 |  21.54x | 2054.42% |          0.53 |       0.05x |     -95.36% |
| ryml_yaml_ievt_str_file          |  313.11 |  40.37x | 3936.63% |          0.28 |       0.02x |     -97.52% |
| ryml_yaml_tree_str_reserve       |  379.42 |  48.91x | 4791.46% |          0.23 |       0.02x |     -97.96% |
| ryml_yaml_tree_str               |  385.06 |  49.64x | 4864.11% |          0.23 |       0.02x |     -97.99% |
| ryml_yaml_tree_ostream           |  176.04 |  22.69x | 2169.44% |          0.51 |       0.04x |     -95.59% |
| ryml_yaml_tree_ofstream          |  157.96 |  20.36x | 1936.37% |          0.56 |       0.05x |     -95.09% |
| ryml_yaml_tree_file              |  187.59 |  24.18x | 2318.39% |          0.47 |       0.04x |     -95.87% |
| ryml_yaml_tree_str_file          |  369.10 |  47.58x | 4658.44% |          0.24 |       0.02x |     -97.90% |
| ryml_yaml_ievt_nosty_str_reserve |  313.83 |  40.46x | 3945.86% |          0.28 |       0.02x |     -97.53% |
| ryml_yaml_ievt_nosty_str         |  221.60 |  28.57x | 2756.82% |          0.40 |       0.04x |     -96.50% |
| ryml_yaml_ievt_nosty_ostream     |  135.11 |  17.42x | 1641.77% |          0.66 |       0.06x |     -94.26% |
| ryml_yaml_ievt_nosty_ofstream    |  122.26 |  15.76x | 1476.20% |          0.73 |       0.06x |     -93.66% |
| ryml_yaml_ievt_nosty_file        |  134.56 |  17.35x | 1634.77% |          0.66 |       0.06x |     -94.24% |
| ryml_yaml_ievt_nosty_str_file    |  219.01 |  28.23x | 2723.46% |          0.41 |       0.04x |     -96.46% |
| ryml_yaml_tree_nosty_str_reserve |  380.13 |  49.01x | 4800.61% |          0.23 |       0.02x |     -97.96% |
| ryml_yaml_tree_nosty_str         |  247.65 |  31.93x | 3092.67% |          0.36 |       0.03x |     -96.87% |
| ryml_yaml_tree_nosty_ostream     |  144.96 |  18.69x | 1768.84% |          0.61 |       0.05x |     -94.65% |
| ryml_yaml_tree_nosty_ofstream    |  131.72 |  16.98x | 1598.14% |          0.67 |       0.06x |     -94.11% |
| ryml_yaml_tree_nosty_file        |  149.50 |  19.27x | 1827.36% |          0.59 |       0.05x |     -94.81% |
| ryml_yaml_tree_nosty_str_file    |  243.65 |  31.41x | 3041.06% |          0.36 |       0.03x |     -96.82% |
| fyaml_str_reserve                |   31.13 |   4.01x |  301.36% |          2.86 |       0.25x |     -75.08% |
| fyaml_str                        |   31.15 |   4.02x |  301.60% |          2.85 |       0.25x |     -75.10% |
| fyaml_ostream                    |   28.39 |   3.66x |  266.02% |          3.13 |       0.27x |     -72.68% |
| yamlcpp_                         |    7.76 |   1.00x |    0.00% |         11.46 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

