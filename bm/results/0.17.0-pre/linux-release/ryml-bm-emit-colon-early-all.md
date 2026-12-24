## emit benchmark: colon-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-colon-early-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-colon-early-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: colon-early

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-colon-early-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-colon-early-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-early: MB/s](./ryml-bm-emit-colon-early-all-mega_bytes_per_second.png)](./ryml-bm-emit-colon-early-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-early: CPU time](./ryml-bm-emit-colon-early-all-cpu_time_ms.png)](./ryml-bm-emit-colon-early-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: colon-early                                          |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1765.56 | 212.84x | 21184.13% |          0.45 |       0.00x |     -99.53% |
| ryml_yaml_ievt_str               | 1920.48 | 231.52x | 23051.69% |          0.42 |       0.00x |     -99.57% |
| ryml_yaml_ievt_ostream           | 2359.54 | 284.45x | 28344.60% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_ievt_ofstream          | 2373.48 | 286.13x | 28512.65% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_ievt_file              | 1805.05 | 217.60x | 21660.12% |          0.44 |       0.00x |     -99.54% |
| ryml_yaml_ievt_str_file          | 1822.01 | 219.65x | 21864.59% |          0.44 |       0.00x |     -99.54% |
| ryml_yaml_tree_str_reserve       | 2424.86 | 292.32x | 29132.06% |          0.33 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2673.33 | 322.27x | 32127.35% |          0.30 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2358.84 | 284.36x | 28336.15% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_tree_ofstream          | 2380.13 | 286.93x | 28592.75% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_tree_file              | 2326.57 | 280.47x | 27947.18% |          0.34 |       0.00x |     -99.64% |
| ryml_yaml_tree_str_file          | 2335.91 | 281.60x | 28059.78% |          0.34 |       0.00x |     -99.64% |
| ryml_yaml_ievt_nosty_str_reserve | 1764.84 | 212.75x | 21175.39% |          0.45 |       0.00x |     -99.53% |
| ryml_yaml_ievt_nosty_str         |  664.18 |  80.07x |  7906.81% |          1.21 |       0.01x |     -98.75% |
| ryml_yaml_ievt_nosty_ostream     |  708.41 |  85.40x |  8439.95% |          1.13 |       0.01x |     -98.83% |
| ryml_yaml_ievt_nosty_ofstream    |  710.01 |  85.59x |  8459.32% |          1.13 |       0.01x |     -98.83% |
| ryml_yaml_ievt_nosty_file        |  661.34 |  79.73x |  7872.60% |          1.21 |       0.01x |     -98.75% |
| ryml_yaml_ievt_nosty_str_file    |  648.89 |  78.22x |  7722.48% |          1.23 |       0.01x |     -98.72% |
| ryml_yaml_tree_nosty_str_reserve | 2388.47 | 287.93x | 28693.39% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_tree_nosty_str         |  741.68 |  89.41x |  8841.11% |          1.08 |       0.01x |     -98.88% |
| ryml_yaml_tree_nosty_ostream     |  720.52 |  86.86x |  8585.96% |          1.11 |       0.01x |     -98.85% |
| ryml_yaml_tree_nosty_ofstream    |  742.41 |  89.50x |  8849.85% |          1.08 |       0.01x |     -98.88% |
| ryml_yaml_tree_nosty_file        |  736.02 |  88.73x |  8772.86% |          1.09 |       0.01x |     -98.87% |
| ryml_yaml_tree_nosty_str_file    |  734.76 |  88.58x |  8757.65% |          1.09 |       0.01x |     -98.87% |
| fyaml_str_reserve                |   47.28 |   5.70x |   469.92% |         16.95 |       0.18x |     -82.45% |
| fyaml_str                        |   47.36 |   5.71x |   470.94% |         16.92 |       0.18x |     -82.48% |
| fyaml_ostream                    |   47.18 |   5.69x |   468.81% |         16.98 |       0.18x |     -82.42% |
| yamlcpp_                         |    8.30 |   1.00x |     0.00% |         96.58 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

