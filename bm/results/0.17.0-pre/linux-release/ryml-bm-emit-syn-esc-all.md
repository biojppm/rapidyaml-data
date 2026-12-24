## emit benchmark: syn-esc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-syn-esc-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-syn-esc-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: syn-esc

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-syn-esc-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-syn-esc-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-esc: MB/s](./ryml-bm-emit-syn-esc-all-mega_bytes_per_second.png)](./ryml-bm-emit-syn-esc-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-esc: CPU time](./ryml-bm-emit-syn-esc-all-cpu_time_ms.png)](./ryml-bm-emit-syn-esc-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: syn-esc                                           |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  512.35 |  31.96x | 3095.64% |          1.87 |       0.03x |     -96.87% |
| ryml_yaml_ievt_str               |  531.82 |  33.17x | 3217.08% |          1.80 |       0.03x |     -96.99% |
| ryml_yaml_ievt_ostream           |  250.65 |  15.63x | 1463.35% |          3.83 |       0.06x |     -93.60% |
| ryml_yaml_ievt_ofstream          |  200.10 |  12.48x | 1148.07% |          4.79 |       0.08x |     -91.99% |
| ryml_yaml_ievt_file              |  244.18 |  15.23x | 1422.98% |          3.93 |       0.07x |     -93.43% |
| ryml_yaml_ievt_str_file          |  511.74 |  31.92x | 3091.86% |          1.87 |       0.03x |     -96.87% |
| ryml_yaml_tree_str_reserve       |  505.68 |  31.54x | 3054.06% |          1.90 |       0.03x |     -96.83% |
| ryml_yaml_tree_str               |  515.76 |  32.17x | 3116.92% |          1.86 |       0.03x |     -96.89% |
| ryml_yaml_tree_ostream           |  269.79 |  16.83x | 1582.75% |          3.55 |       0.06x |     -94.06% |
| ryml_yaml_tree_ofstream          |  227.79 |  14.21x | 1320.80% |          4.21 |       0.07x |     -92.96% |
| ryml_yaml_tree_file              |  247.00 |  15.41x | 1440.58% |          3.88 |       0.06x |     -93.51% |
| ryml_yaml_tree_str_file          |  503.74 |  31.42x | 3041.93% |          1.90 |       0.03x |     -96.82% |
| ryml_yaml_ievt_nosty_str_reserve |  507.81 |  31.67x | 3067.36% |          1.89 |       0.03x |     -96.84% |
| ryml_yaml_ievt_nosty_str         |  432.46 |  26.97x | 2597.35% |          2.22 |       0.04x |     -96.29% |
| ryml_yaml_ievt_nosty_ostream     |  262.94 |  16.40x | 1540.03% |          3.65 |       0.06x |     -93.90% |
| ryml_yaml_ievt_nosty_ofstream    |  242.28 |  15.11x | 1411.19% |          3.96 |       0.07x |     -93.38% |
| ryml_yaml_ievt_nosty_file        |  277.54 |  17.31x | 1631.11% |          3.45 |       0.06x |     -94.22% |
| ryml_yaml_ievt_nosty_str_file    |  417.64 |  26.05x | 2504.91% |          2.30 |       0.04x |     -96.16% |
| ryml_yaml_tree_nosty_str_reserve |  504.94 |  31.49x | 3049.45% |          1.90 |       0.03x |     -96.82% |
| ryml_yaml_tree_nosty_str         |  442.28 |  27.59x | 2658.60% |          2.17 |       0.04x |     -96.37% |
| ryml_yaml_tree_nosty_ostream     |  277.64 |  17.32x | 1631.69% |          3.45 |       0.06x |     -94.23% |
| ryml_yaml_tree_nosty_ofstream    |  258.16 |  16.10x | 1510.24% |          3.71 |       0.06x |     -93.79% |
| ryml_yaml_tree_nosty_file        |  305.13 |  19.03x | 1803.16% |          3.14 |       0.05x |     -94.75% |
| ryml_yaml_tree_nosty_str_file    |  426.00 |  26.57x | 2557.10% |          2.25 |       0.04x |     -96.24% |
| fyaml_str_reserve                |   37.88 |   2.36x |  136.24% |         25.32 |       0.42x |     -57.67% |
| fyaml_str                        |   38.00 |   2.37x |  136.99% |         25.24 |       0.42x |     -57.80% |
| fyaml_ostream                    |   36.69 |   2.29x |  128.84% |         26.14 |       0.44x |     -56.30% |
| yamlcpp_                         |   16.03 |   1.00x |    0.00% |         59.81 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

