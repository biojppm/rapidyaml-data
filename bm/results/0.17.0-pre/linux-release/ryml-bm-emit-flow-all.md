## emit benchmark: flow

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-flow-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-flow-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: flow

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-flow-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-flow-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-flow: MB/s](./ryml-bm-emit-flow-all-mega_bytes_per_second.png)](./ryml-bm-emit-flow-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-flow: CPU time](./ryml-bm-emit-flow-all-cpu_time_ms.png)](./ryml-bm-emit-flow-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                             emit benchmark: flow                                             |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  707.49 | 132.64x | 13164.43% |         48.97 |       0.01x |     -99.25% |
| ryml_yaml_ievt_str               |  745.93 | 139.85x | 13884.98% |         46.44 |       0.01x |     -99.28% |
| ryml_yaml_ievt_ostream           |  437.95 |  82.11x |  8110.94% |         79.10 |       0.01x |     -98.78% |
| ryml_yaml_ievt_ofstream          |  388.48 |  72.83x |  7183.35% |         89.18 |       0.01x |     -98.63% |
| ryml_yaml_ievt_file              |  387.40 |  72.63x |  7163.12% |         89.43 |       0.01x |     -98.62% |
| ryml_yaml_ievt_str_file          |  667.17 | 125.08x | 12408.47% |         51.93 |       0.01x |     -99.20% |
| ryml_yaml_tree_str_reserve       |  600.68 | 112.62x | 11161.75% |         57.67 |       0.01x |     -99.11% |
| ryml_yaml_tree_str               |  570.36 | 106.93x | 10593.43% |         60.74 |       0.01x |     -99.06% |
| ryml_yaml_tree_ostream           |  372.18 |  69.78x |  6877.72% |         93.08 |       0.01x |     -98.57% |
| ryml_yaml_tree_ofstream          |  343.47 |  64.39x |  6339.49% |        100.86 |       0.02x |     -98.45% |
| ryml_yaml_tree_file              |  332.24 |  62.29x |  6128.90% |        104.27 |       0.02x |     -98.39% |
| ryml_yaml_tree_str_file          |  515.92 |  96.73x |  9572.75% |         67.15 |       0.01x |     -98.97% |
| ryml_yaml_ievt_nosty_str_reserve |  707.91 | 132.72x | 13172.28% |         48.94 |       0.01x |     -99.25% |
| ryml_yaml_ievt_nosty_str         |  310.41 |  58.20x |  5719.71% |        111.61 |       0.02x |     -98.28% |
| ryml_yaml_ievt_nosty_ostream     |  244.29 |  45.80x |  4480.12% |        141.81 |       0.02x |     -97.82% |
| ryml_yaml_ievt_nosty_ofstream    |  226.64 |  42.49x |  4149.07% |        152.86 |       0.02x |     -97.65% |
| ryml_yaml_ievt_nosty_file        |  227.18 |  42.59x |  4159.26% |        152.50 |       0.02x |     -97.65% |
| ryml_yaml_ievt_nosty_str_file    |  296.35 |  55.56x |  5456.14% |        116.90 |       0.02x |     -98.20% |
| ryml_yaml_tree_nosty_str_reserve |  581.64 | 109.05x | 10804.87% |         59.56 |       0.01x |     -99.08% |
| ryml_yaml_tree_nosty_str         |  267.81 |  50.21x |  4920.98% |        129.36 |       0.02x |     -98.01% |
| ryml_yaml_tree_nosty_ostream     |   92.84 |  17.41x |  1640.62% |        373.15 |       0.06x |     -94.25% |
| ryml_yaml_tree_nosty_ofstream    |   98.79 |  18.52x |  1752.22% |        350.67 |       0.05x |     -94.60% |
| ryml_yaml_tree_nosty_file        |  139.82 |  26.21x |  2521.39% |        247.78 |       0.04x |     -96.19% |
| ryml_yaml_tree_nosty_str_file    |  231.65 |  43.43x |  4243.15% |        149.55 |       0.02x |     -97.70% |
| fyaml_str_reserve                |   23.40 |   4.39x |   338.68% |       1480.61 |       0.23x |     -77.20% |
| fyaml_str                        |   23.95 |   4.49x |   348.99% |       1446.61 |       0.22x |     -77.73% |
| fyaml_ostream                    |   22.72 |   4.26x |   325.89% |       1525.08 |       0.23x |     -76.52% |
| yamlcpp_                         |    5.33 |   1.00x |     0.00% |       6495.17 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

