## emit benchmark: small-test-case

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-small-test-case-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-small-test-case-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: small-test-case

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-small-test-case-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-small-test-case-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-small-test-case: MB/s](./ryml-bm-emit-small-test-case-all-mega_bytes_per_second.png)](./ryml-bm-emit-small-test-case-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-small-test-case: CPU time](./ryml-bm-emit-small-test-case-all-cpu_time_ms.png)](./ryml-bm-emit-small-test-case-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                       emit benchmark: small-test-case                                       |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  537.00 |  51.47x | 5047.25% |          0.54 |       0.02x |     -98.06% |
| ryml_yaml_ievt_str               |  545.10 |  52.25x | 5124.87% |          0.53 |       0.02x |     -98.09% |
| ryml_yaml_ievt_ostream           |  385.08 |  36.91x | 3591.08% |          0.75 |       0.03x |     -97.29% |
| ryml_yaml_ievt_ofstream          |  308.83 |  29.60x | 2860.15% |          0.94 |       0.03x |     -96.62% |
| ryml_yaml_ievt_file              |  382.76 |  36.69x | 3568.85% |          0.76 |       0.03x |     -97.27% |
| ryml_yaml_ievt_str_file          |  534.93 |  51.27x | 5027.41% |          0.54 |       0.02x |     -98.05% |
| ryml_yaml_tree_str_reserve       |  510.20 |  48.90x | 4790.36% |          0.57 |       0.02x |     -97.96% |
| ryml_yaml_tree_str               |  519.25 |  49.77x | 4877.09% |          0.56 |       0.02x |     -97.99% |
| ryml_yaml_tree_ostream           |  453.31 |  43.45x | 4245.10% |          0.64 |       0.02x |     -97.70% |
| ryml_yaml_tree_ofstream          |  406.24 |  38.94x | 3793.93% |          0.71 |       0.03x |     -97.43% |
| ryml_yaml_tree_file              |  394.16 |  37.78x | 3678.12% |          0.73 |       0.03x |     -97.35% |
| ryml_yaml_tree_str_file          |  507.87 |  48.68x | 4768.04% |          0.57 |       0.02x |     -97.95% |
| ryml_yaml_ievt_nosty_str_reserve |  536.62 |  51.44x | 5043.59% |          0.54 |       0.02x |     -98.06% |
| ryml_yaml_ievt_nosty_str         |  379.47 |  36.37x | 3537.31% |          0.76 |       0.03x |     -97.25% |
| ryml_yaml_ievt_nosty_ostream     |  315.00 |  30.19x | 2919.31% |          0.92 |       0.03x |     -96.69% |
| ryml_yaml_ievt_nosty_ofstream    |  276.53 |  26.51x | 2550.60% |          1.05 |       0.04x |     -96.23% |
| ryml_yaml_ievt_nosty_file        |  298.28 |  28.59x | 2759.08% |          0.97 |       0.03x |     -96.50% |
| ryml_yaml_ievt_nosty_str_file    |  375.35 |  35.98x | 3497.77% |          0.77 |       0.03x |     -97.22% |
| ryml_yaml_tree_nosty_str_reserve |  515.63 |  49.42x | 4842.42% |          0.56 |       0.02x |     -97.98% |
| ryml_yaml_tree_nosty_str         |  493.04 |  47.26x | 4625.83% |          0.59 |       0.02x |     -97.88% |
| ryml_yaml_tree_nosty_ostream     |  298.54 |  28.62x | 2761.51% |          0.97 |       0.03x |     -96.51% |
| ryml_yaml_tree_nosty_ofstream    |  282.36 |  27.06x | 2606.43% |          1.02 |       0.04x |     -96.31% |
| ryml_yaml_tree_nosty_file        |  323.88 |  31.04x | 3004.48% |          0.89 |       0.03x |     -96.78% |
| ryml_yaml_tree_nosty_str_file    |  479.08 |  45.92x | 4492.03% |          0.60 |       0.02x |     -97.82% |
| fyaml_str_reserve                |   64.33 |   6.17x |  516.57% |          4.49 |       0.16x |     -83.78% |
| fyaml_str                        |   64.25 |   6.16x |  515.88% |          4.50 |       0.16x |     -83.76% |
| fyaml_ostream                    |   59.14 |   5.67x |  466.86% |          4.89 |       0.18x |     -82.36% |
| yamlcpp_                         |   10.43 |   1.00x |    0.00% |         27.71 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

