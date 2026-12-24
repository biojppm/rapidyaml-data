## emit benchmark: style_maps_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_maps_flow_outer1000_inner100                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  285.16 |  57.67x | 5666.98% |          2.75 |       0.02x |     -98.27% |
| ryml_yaml_ievt_str               |  291.01 |  58.85x | 5785.28% |          2.69 |       0.02x |     -98.30% |
| ryml_yaml_ievt_ostream           |  171.28 |  34.64x | 3363.81% |          4.57 |       0.03x |     -97.11% |
| ryml_yaml_ievt_ofstream          |  152.01 |  30.74x | 2974.08% |          5.15 |       0.03x |     -96.75% |
| ryml_yaml_ievt_file              |  159.75 |  32.31x | 3130.62% |          4.90 |       0.03x |     -96.90% |
| ryml_yaml_ievt_str_file          |  284.47 |  57.53x | 5652.87% |          2.75 |       0.02x |     -98.26% |
| ryml_yaml_tree_str_reserve       |  391.65 |  79.20x | 7820.40% |          2.00 |       0.01x |     -98.74% |
| ryml_yaml_tree_str               |  399.32 |  80.76x | 7975.57% |          1.96 |       0.01x |     -98.76% |
| ryml_yaml_tree_ostream           |  197.69 |  39.98x | 3897.94% |          3.96 |       0.03x |     -97.50% |
| ryml_yaml_tree_ofstream          |  170.29 |  34.44x | 3343.89% |          4.60 |       0.03x |     -97.10% |
| ryml_yaml_tree_file              |  187.17 |  37.85x | 3685.19% |          4.18 |       0.03x |     -97.36% |
| ryml_yaml_tree_str_file          |  385.21 |  77.90x | 7690.21% |          2.03 |       0.01x |     -98.72% |
| ryml_yaml_ievt_nosty_str_reserve |  284.62 |  57.56x | 5655.96% |          2.75 |       0.02x |     -98.26% |
| ryml_yaml_ievt_nosty_str         |  202.63 |  40.98x | 3997.90% |          3.86 |       0.02x |     -97.56% |
| ryml_yaml_ievt_nosty_ostream     |  138.26 |  27.96x | 2696.08% |          5.66 |       0.04x |     -96.42% |
| ryml_yaml_ievt_nosty_ofstream    |  125.00 |  25.28x | 2428.00% |          6.26 |       0.04x |     -96.04% |
| ryml_yaml_ievt_nosty_file        |  130.34 |  26.36x | 2535.97% |          6.01 |       0.04x |     -96.21% |
| ryml_yaml_ievt_nosty_str_file    |  199.83 |  40.41x | 3941.33% |          3.92 |       0.02x |     -97.53% |
| ryml_yaml_tree_nosty_str_reserve |  392.60 |  79.40x | 7839.75% |          1.99 |       0.01x |     -98.74% |
| ryml_yaml_tree_nosty_str         |  223.79 |  45.26x | 4425.88% |          3.50 |       0.02x |     -97.79% |
| ryml_yaml_tree_nosty_ostream     |  129.24 |  26.14x | 2513.66% |          6.06 |       0.04x |     -96.17% |
| ryml_yaml_tree_nosty_ofstream    |  116.65 |  23.59x | 2259.01% |          6.71 |       0.04x |     -95.76% |
| ryml_yaml_tree_nosty_file        |  131.79 |  26.65x | 2565.15% |          5.94 |       0.04x |     -96.25% |
| ryml_yaml_tree_nosty_str_file    |  218.13 |  44.11x | 4311.35% |          3.59 |       0.02x |     -97.73% |
| fyaml_str_reserve                |   28.72 |   5.81x |  480.83% |         27.26 |       0.17x |     -82.78% |
| fyaml_str                        |   28.62 |   5.79x |  478.78% |         27.36 |       0.17x |     -82.72% |
| fyaml_ostream                    |   25.11 |   5.08x |  407.72% |         31.19 |       0.20x |     -80.30% |
| yamlcpp_                         |    4.94 |   1.00x |    0.00% |        158.35 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

