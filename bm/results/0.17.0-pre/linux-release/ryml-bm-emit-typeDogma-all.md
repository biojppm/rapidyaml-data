## emit benchmark: typeDogma

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-typeDogma-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-typeDogma-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: typeDogma

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-typeDogma-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-typeDogma-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeDogma: MB/s](./ryml-bm-emit-typeDogma-all-mega_bytes_per_second.png)](./ryml-bm-emit-typeDogma-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeDogma: CPU time](./ryml-bm-emit-typeDogma-all-cpu_time_ms.png)](./ryml-bm-emit-typeDogma-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: typeDogma                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  464.59 |  73.20x | 7220.02% |         46.30 |       0.01x |     -98.63% |
| ryml_yaml_ievt_str               |  438.70 |  69.12x | 6812.09% |         49.03 |       0.01x |     -98.55% |
| ryml_yaml_ievt_ostream           |  224.76 |  35.41x | 3441.28% |         95.70 |       0.03x |     -97.18% |
| ryml_yaml_ievt_ofstream          |  201.15 |  31.69x | 3069.36% |        106.93 |       0.03x |     -96.84% |
| ryml_yaml_ievt_file              |  244.97 |  38.60x | 3759.71% |         87.80 |       0.03x |     -97.41% |
| ryml_yaml_ievt_str_file          |  399.50 |  62.95x | 6194.52% |         53.84 |       0.02x |     -98.41% |
| ryml_yaml_tree_str_reserve       |  454.74 |  71.65x | 7064.88% |         47.30 |       0.01x |     -98.60% |
| ryml_yaml_tree_str               |  429.72 |  67.71x | 6670.61% |         50.05 |       0.01x |     -98.52% |
| ryml_yaml_tree_ostream           |  216.57 |  34.12x | 3312.32% |         99.32 |       0.03x |     -97.07% |
| ryml_yaml_tree_ofstream          |  204.23 |  32.18x | 3117.84% |        105.32 |       0.03x |     -96.89% |
| ryml_yaml_tree_file              |  253.44 |  39.93x | 3893.19% |         84.87 |       0.03x |     -97.50% |
| ryml_yaml_tree_str_file          |  401.57 |  63.27x | 6227.16% |         53.56 |       0.02x |     -98.42% |
| ryml_yaml_ievt_nosty_str_reserve |  471.36 |  74.27x | 7326.71% |         45.63 |       0.01x |     -98.65% |
| ryml_yaml_ievt_nosty_str         |  273.50 |  43.09x | 4209.32% |         78.64 |       0.02x |     -97.68% |
| ryml_yaml_ievt_nosty_ostream     |  179.09 |  28.22x | 2721.73% |        120.10 |       0.04x |     -96.46% |
| ryml_yaml_ievt_nosty_ofstream    |  164.79 |  25.96x | 2496.42% |        130.53 |       0.04x |     -96.15% |
| ryml_yaml_ievt_nosty_file        |  190.12 |  29.96x | 2895.56% |        113.13 |       0.03x |     -96.66% |
| ryml_yaml_ievt_nosty_str_file    |  263.28 |  41.48x | 4048.23% |         81.70 |       0.02x |     -97.59% |
| ryml_yaml_tree_nosty_str_reserve |  463.33 |  73.00x | 7200.13% |         46.42 |       0.01x |     -98.63% |
| ryml_yaml_tree_nosty_str         |  290.74 |  45.81x | 4480.95% |         73.98 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_ostream     |  180.36 |  28.42x | 2741.70% |        119.26 |       0.04x |     -96.48% |
| ryml_yaml_tree_nosty_ofstream    |  170.69 |  26.89x | 2589.36% |        126.02 |       0.04x |     -96.28% |
| ryml_yaml_tree_nosty_file        |  201.17 |  31.70x | 3069.66% |        106.92 |       0.03x |     -96.85% |
| ryml_yaml_tree_nosty_str_file    |  274.55 |  43.26x | 4225.86% |         78.34 |       0.02x |     -97.69% |
| fyaml_str_reserve                |   20.41 |   3.22x |  221.61% |       1053.74 |       0.31x |     -68.91% |
| fyaml_str                        |   20.36 |   3.21x |  220.85% |       1056.26 |       0.31x |     -68.83% |
| fyaml_ostream                    |   19.52 |   3.08x |  207.54% |       1101.99 |       0.33x |     -67.48% |
| yamlcpp_                         |    6.35 |   1.00x |    0.00% |       3388.99 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

