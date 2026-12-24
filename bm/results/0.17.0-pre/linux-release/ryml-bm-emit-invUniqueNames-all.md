## emit benchmark: invUniqueNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invUniqueNames-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invUniqueNames-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invUniqueNames

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invUniqueNames-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invUniqueNames-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invUniqueNames: MB/s](./ryml-bm-emit-invUniqueNames-all-mega_bytes_per_second.png)](./ryml-bm-emit-invUniqueNames-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invUniqueNames: CPU time](./ryml-bm-emit-invUniqueNames-all-cpu_time_ms.png)](./ryml-bm-emit-invUniqueNames-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                        emit benchmark: invUniqueNames                                       |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  599.71 |  84.61x | 8361.09% |         40.73 |       0.01x |     -98.82% |
| ryml_yaml_ievt_str               |  628.76 |  88.71x | 8771.01% |         38.85 |       0.01x |     -98.87% |
| ryml_yaml_ievt_ostream           |  358.59 |  50.59x | 4959.19% |         68.12 |       0.02x |     -98.02% |
| ryml_yaml_ievt_ofstream          |  319.39 |  45.06x | 4406.19% |         76.48 |       0.02x |     -97.78% |
| ryml_yaml_ievt_file              |  355.90 |  50.21x | 4921.31% |         68.63 |       0.02x |     -98.01% |
| ryml_yaml_ievt_str_file          |  581.94 |  82.10x | 8110.32% |         41.97 |       0.01x |     -98.78% |
| ryml_yaml_tree_str_reserve       |  621.80 |  87.73x | 8672.80% |         39.28 |       0.01x |     -98.86% |
| ryml_yaml_tree_str               |  604.43 |  85.28x | 8427.72% |         40.41 |       0.01x |     -98.83% |
| ryml_yaml_tree_ostream           |  364.26 |  51.39x | 5039.25% |         67.06 |       0.02x |     -98.05% |
| ryml_yaml_tree_ofstream          |  335.55 |  47.34x | 4634.13% |         72.79 |       0.02x |     -97.89% |
| ryml_yaml_tree_file              |  379.66 |  53.57x | 5256.54% |         64.34 |       0.02x |     -98.13% |
| ryml_yaml_tree_str_file          |  550.84 |  77.72x | 7671.60% |         44.34 |       0.01x |     -98.71% |
| ryml_yaml_ievt_nosty_str_reserve |  592.00 |  83.52x | 8252.35% |         41.26 |       0.01x |     -98.80% |
| ryml_yaml_ievt_nosty_str         |  372.09 |  52.50x | 5149.65% |         65.65 |       0.02x |     -98.10% |
| ryml_yaml_ievt_nosty_ostream     |  256.31 |  36.16x | 3516.20% |         95.30 |       0.03x |     -97.23% |
| ryml_yaml_ievt_nosty_ofstream    |  233.15 |  32.89x | 3189.42% |        104.77 |       0.03x |     -96.96% |
| ryml_yaml_ievt_nosty_file        |  247.16 |  34.87x | 3387.04% |         98.83 |       0.03x |     -97.13% |
| ryml_yaml_ievt_nosty_str_file    |  354.59 |  50.03x | 4902.80% |         68.88 |       0.02x |     -98.00% |
| ryml_yaml_tree_nosty_str_reserve |  591.01 |  83.38x | 8238.41% |         41.33 |       0.01x |     -98.80% |
| ryml_yaml_tree_nosty_str         |  364.34 |  51.40x | 5040.36% |         67.04 |       0.02x |     -98.05% |
| ryml_yaml_tree_nosty_ostream     |  269.42 |  38.01x | 3701.12% |         90.66 |       0.03x |     -97.37% |
| ryml_yaml_tree_nosty_ofstream    |  246.92 |  34.84x | 3383.67% |         98.92 |       0.03x |     -97.13% |
| ryml_yaml_tree_nosty_file        |  258.52 |  36.47x | 3547.40% |         94.48 |       0.03x |     -97.26% |
| ryml_yaml_tree_nosty_str_file    |  329.13 |  46.44x | 4543.59% |         74.21 |       0.02x |     -97.85% |
| fyaml_str_reserve                |   20.10 |   2.84x |  183.60% |       1215.14 |       0.35x |     -64.74% |
| fyaml_str                        |   20.28 |   2.86x |  186.09% |       1204.58 |       0.35x |     -65.05% |
| fyaml_ostream                    |   19.85 |   2.80x |  180.11% |       1230.30 |       0.36x |     -64.30% |
| yamlcpp_                         |    7.09 |   1.00x |    0.00% |       3446.17 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

