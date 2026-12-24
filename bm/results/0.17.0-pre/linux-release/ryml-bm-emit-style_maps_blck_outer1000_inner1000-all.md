## emit benchmark: style_maps_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner1000: MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner1000: CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                             emit benchmark: style_maps_blck_outer1000_inner1000                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  390.64 |  58.05x | 5705.05% |         27.60 |       0.02x |     -98.28% |
| ryml_yaml_ievt_str               |  401.43 |  59.65x | 5865.47% |         26.85 |       0.02x |     -98.32% |
| ryml_yaml_ievt_ostream           |  201.20 |  29.90x | 2889.84% |         53.58 |       0.03x |     -96.66% |
| ryml_yaml_ievt_ofstream          |  179.48 |  26.67x | 2567.19% |         60.06 |       0.04x |     -96.25% |
| ryml_yaml_ievt_file              |  202.88 |  30.15x | 2914.87% |         53.14 |       0.03x |     -96.68% |
| ryml_yaml_ievt_str_file          |  388.17 |  57.68x | 5668.30% |         27.77 |       0.02x |     -98.27% |
| ryml_yaml_tree_str_reserve       |  435.83 |  64.77x | 6376.54% |         24.73 |       0.02x |     -98.46% |
| ryml_yaml_tree_str               |  437.25 |  64.98x | 6397.65% |         24.65 |       0.02x |     -98.46% |
| ryml_yaml_tree_ostream           |  216.63 |  32.19x | 3119.25% |         49.76 |       0.03x |     -96.89% |
| ryml_yaml_tree_ofstream          |  188.66 |  28.04x | 2703.50% |         57.14 |       0.04x |     -96.43% |
| ryml_yaml_tree_file              |  226.80 |  33.70x | 3270.28% |         47.53 |       0.03x |     -97.03% |
| ryml_yaml_tree_str_file          |  406.38 |  60.39x | 5939.02% |         26.53 |       0.02x |     -98.34% |
| ryml_yaml_ievt_nosty_str_reserve |  386.57 |  57.45x | 5644.55% |         27.89 |       0.02x |     -98.26% |
| ryml_yaml_ievt_nosty_str         |  257.84 |  38.32x | 3731.64% |         41.81 |       0.03x |     -97.39% |
| ryml_yaml_ievt_nosty_ostream     |  158.98 |  23.62x | 2262.50% |         67.81 |       0.04x |     -95.77% |
| ryml_yaml_ievt_nosty_ofstream    |  143.03 |  21.25x | 2025.42% |         75.37 |       0.05x |     -95.30% |
| ryml_yaml_ievt_nosty_file        |  156.49 |  23.25x | 2225.45% |         68.89 |       0.04x |     -95.70% |
| ryml_yaml_ievt_nosty_str_file    |  253.30 |  37.64x | 3664.19% |         42.56 |       0.03x |     -97.34% |
| ryml_yaml_tree_nosty_str_reserve |  443.32 |  65.88x | 6487.96% |         24.32 |       0.02x |     -98.48% |
| ryml_yaml_tree_nosty_str         |  264.10 |  39.25x | 3824.62% |         40.82 |       0.03x |     -97.45% |
| ryml_yaml_tree_nosty_ostream     |  173.17 |  25.73x | 2473.41% |         62.25 |       0.04x |     -96.11% |
| ryml_yaml_tree_nosty_ofstream    |  154.78 |  23.00x | 2200.17% |         69.65 |       0.04x |     -95.65% |
| ryml_yaml_tree_nosty_file        |  176.27 |  26.19x | 2519.48% |         61.16 |       0.04x |     -96.18% |
| ryml_yaml_tree_nosty_str_file    |  255.30 |  37.94x | 3693.89% |         42.22 |       0.03x |     -97.36% |
| fyaml_str_reserve                |   17.74 |   2.64x |  163.63% |        607.65 |       0.38x |     -62.07% |
| fyaml_str                        |   16.90 |   2.51x |  151.19% |        637.74 |       0.40x |     -60.19% |
| fyaml_ostream                    |   16.45 |   2.44x |  144.44% |        655.36 |       0.41x |     -59.09% |
| yamlcpp_                         |    6.73 |   1.00x |    0.00% |       1601.95 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

