## emit benchmark: seq-short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-short-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-short-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-short

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-short-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-short-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-short: MB/s](./ryml-bm-emit-seq-short-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-short-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-short: CPU time](./ryml-bm-emit-seq-short-all-cpu_time_ms.png)](./ryml-bm-emit-seq-short-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: seq-short                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  741.67 |  93.38x | 9238.46% |          1.21 |       0.01x |     -98.93% |
| ryml_yaml_ievt_str               |  781.25 |  98.37x | 9736.75% |          1.15 |       0.01x |     -98.98% |
| ryml_yaml_ievt_ostream           |  533.57 |  67.18x | 6618.28% |          1.69 |       0.01x |     -98.51% |
| ryml_yaml_ievt_ofstream          |  477.10 |  60.07x | 5907.27% |          1.88 |       0.02x |     -98.34% |
| ryml_yaml_ievt_file              |  520.03 |  65.48x | 6447.71% |          1.73 |       0.02x |     -98.47% |
| ryml_yaml_ievt_str_file          |  735.53 |  92.61x | 9161.14% |          1.22 |       0.01x |     -98.92% |
| ryml_yaml_tree_str_reserve       |  693.53 |  87.32x | 8632.29% |          1.30 |       0.01x |     -98.85% |
| ryml_yaml_tree_str               |  719.09 |  90.54x | 8954.07% |          1.25 |       0.01x |     -98.90% |
| ryml_yaml_tree_ostream           |  527.97 |  66.48x | 6547.70% |          1.70 |       0.02x |     -98.50% |
| ryml_yaml_tree_ofstream          |  477.21 |  60.09x | 5908.64% |          1.88 |       0.02x |     -98.34% |
| ryml_yaml_tree_file              |  529.07 |  66.62x | 6561.60% |          1.70 |       0.02x |     -98.50% |
| ryml_yaml_tree_str_file          |  684.91 |  86.24x | 8523.79% |          1.31 |       0.01x |     -98.84% |
| ryml_yaml_ievt_nosty_str_reserve |  739.73 |  93.14x | 9214.04% |          1.22 |       0.01x |     -98.93% |
| ryml_yaml_ievt_nosty_str         |  416.07 |  52.39x | 5138.79% |          2.16 |       0.02x |     -98.09% |
| ryml_yaml_ievt_nosty_ostream     |  337.68 |  42.52x | 4151.76% |          2.66 |       0.02x |     -97.65% |
| ryml_yaml_ievt_nosty_ofstream    |  318.48 |  40.10x | 3910.02% |          2.82 |       0.02x |     -97.51% |
| ryml_yaml_ievt_nosty_file        |  327.30 |  41.21x | 4021.04% |          2.75 |       0.02x |     -97.57% |
| ryml_yaml_ievt_nosty_str_file    |  404.27 |  50.90x | 4990.24% |          2.22 |       0.02x |     -98.04% |
| ryml_yaml_tree_nosty_str_reserve |  708.86 |  89.25x | 8825.34% |          1.27 |       0.01x |     -98.88% |
| ryml_yaml_tree_nosty_str         |  400.87 |  50.47x | 4947.34% |          2.24 |       0.02x |     -98.02% |
| ryml_yaml_tree_nosty_ostream     |  334.74 |  42.15x | 4114.76% |          2.69 |       0.02x |     -97.63% |
| ryml_yaml_tree_nosty_ofstream    |  309.90 |  39.02x | 3802.00% |          2.90 |       0.03x |     -97.44% |
| ryml_yaml_tree_nosty_file        |  328.41 |  41.35x | 4035.10% |          2.74 |       0.02x |     -97.58% |
| ryml_yaml_tree_nosty_str_file    |  387.41 |  48.78x | 4777.89% |          2.32 |       0.02x |     -97.95% |
| fyaml_str_reserve                |   36.30 |   4.57x |  357.05% |         24.77 |       0.22x |     -78.12% |
| fyaml_str                        |   36.24 |   4.56x |  356.29% |         24.81 |       0.22x |     -78.08% |
| fyaml_ostream                    |   34.39 |   4.33x |  333.02% |         26.14 |       0.23x |     -76.91% |
| yamlcpp_                         |    7.94 |   1.00x |    0.00% |        113.20 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

