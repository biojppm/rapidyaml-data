## emit benchmark: style_maps_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                             emit benchmark: style_maps_flow_outer1000_inner1000                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  317.12 |  65.26x | 6425.90% |         27.70 |       0.02x |     -98.47% |
| ryml_yaml_ievt_str               |  324.88 |  66.86x | 6585.62% |         27.04 |       0.01x |     -98.50% |
| ryml_yaml_ievt_ostream           |  189.61 |  39.02x | 3801.79% |         46.33 |       0.03x |     -97.44% |
| ryml_yaml_ievt_ofstream          |  168.36 |  34.65x | 3364.55% |         52.17 |       0.03x |     -97.11% |
| ryml_yaml_ievt_file              |  173.13 |  35.63x | 3462.72% |         50.74 |       0.03x |     -97.19% |
| ryml_yaml_ievt_str_file          |  313.51 |  64.52x | 6351.61% |         28.02 |       0.02x |     -98.45% |
| ryml_yaml_tree_str_reserve       |  400.35 |  82.39x | 8138.70% |         21.94 |       0.01x |     -98.79% |
| ryml_yaml_tree_str               |  389.19 |  80.09x | 7908.91% |         22.57 |       0.01x |     -98.75% |
| ryml_yaml_tree_ostream           |  216.41 |  44.53x | 4353.36% |         40.59 |       0.02x |     -97.75% |
| ryml_yaml_tree_ofstream          |  184.95 |  38.06x | 3705.94% |         47.49 |       0.03x |     -97.37% |
| ryml_yaml_tree_file              |  204.08 |  42.00x | 4099.70% |         43.04 |       0.02x |     -97.62% |
| ryml_yaml_tree_str_file          |  376.51 |  77.48x | 7648.12% |         23.33 |       0.01x |     -98.71% |
| ryml_yaml_ievt_nosty_str_reserve |  315.99 |  65.03x | 6402.56% |         27.80 |       0.02x |     -98.46% |
| ryml_yaml_ievt_nosty_str         |  214.65 |  44.17x | 4317.22% |         40.92 |       0.02x |     -97.74% |
| ryml_yaml_ievt_nosty_ostream     |  149.52 |  30.77x | 2976.83% |         58.75 |       0.03x |     -96.75% |
| ryml_yaml_ievt_nosty_ofstream    |  135.05 |  27.79x | 2679.22% |         65.04 |       0.04x |     -96.40% |
| ryml_yaml_ievt_nosty_file        |  138.83 |  28.57x | 2756.83% |         63.27 |       0.04x |     -96.50% |
| ryml_yaml_ievt_nosty_str_file    |  209.60 |  43.13x | 4213.21% |         41.91 |       0.02x |     -97.68% |
| ryml_yaml_tree_nosty_str_reserve |  389.86 |  80.23x | 7922.78% |         22.53 |       0.01x |     -98.75% |
| ryml_yaml_tree_nosty_str         |  215.12 |  44.27x | 4326.94% |         40.83 |       0.02x |     -97.74% |
| ryml_yaml_tree_nosty_ostream     |  140.79 |  28.97x | 2797.34% |         62.39 |       0.03x |     -96.55% |
| ryml_yaml_tree_nosty_ofstream    |  125.09 |  25.74x | 2474.20% |         70.22 |       0.04x |     -96.12% |
| ryml_yaml_tree_nosty_file        |  144.05 |  29.64x | 2864.39% |         60.98 |       0.03x |     -96.63% |
| ryml_yaml_tree_nosty_str_file    |  208.51 |  42.91x | 4190.76% |         42.13 |       0.02x |     -97.67% |
| fyaml_str_reserve                |   14.92 |   3.07x |  207.08% |        588.66 |       0.33x |     -67.43% |
| fyaml_str                        |   14.92 |   3.07x |  207.07% |        588.68 |       0.33x |     -67.43% |
| fyaml_ostream                    |   14.30 |   2.94x |  194.35% |        614.11 |       0.34x |     -66.03% |
| yamlcpp_                         |    4.86 |   1.00x |    0.00% |       1807.62 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

