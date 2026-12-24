## emit benchmark: invItems

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invItems-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invItems-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invItems

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invItems-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invItems-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invItems: MB/s](./ryml-bm-emit-invItems-all-mega_bytes_per_second.png)](./ryml-bm-emit-invItems-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invItems: CPU time](./ryml-bm-emit-invItems-all-cpu_time_ms.png)](./ryml-bm-emit-invItems-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: invItems                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  532.43 |  74.69x | 7368.58% |        104.77 |       0.01x |     -98.66% |
| ryml_yaml_ievt_str               |  551.12 |  77.31x | 7630.75% |        101.22 |       0.01x |     -98.71% |
| ryml_yaml_ievt_ostream           |  258.17 |  36.21x | 3521.45% |        216.07 |       0.03x |     -97.24% |
| ryml_yaml_ievt_ofstream          |  236.86 |  33.23x | 3222.56% |        235.50 |       0.03x |     -96.99% |
| ryml_yaml_ievt_file              |  284.98 |  39.98x | 3897.56% |        195.74 |       0.03x |     -97.50% |
| ryml_yaml_ievt_str_file          |  510.46 |  71.60x | 7060.37% |        109.28 |       0.01x |     -98.60% |
| ryml_yaml_tree_str_reserve       |  565.43 |  79.31x | 7831.45% |         98.65 |       0.01x |     -98.74% |
| ryml_yaml_tree_str               |  510.40 |  71.60x | 7059.51% |        109.29 |       0.01x |     -98.60% |
| ryml_yaml_tree_ostream           |  281.24 |  39.45x | 3845.10% |        198.34 |       0.03x |     -97.47% |
| ryml_yaml_tree_ofstream          |  257.24 |  36.08x | 3508.40% |        216.85 |       0.03x |     -97.23% |
| ryml_yaml_tree_file              |  318.48 |  44.67x | 4367.44% |        175.15 |       0.02x |     -97.76% |
| ryml_yaml_tree_str_file          |  445.91 |  62.55x | 6154.99% |        125.10 |       0.02x |     -98.40% |
| ryml_yaml_ievt_nosty_str_reserve |  538.43 |  75.53x | 7452.71% |        103.60 |       0.01x |     -98.68% |
| ryml_yaml_ievt_nosty_str         |  347.35 |  48.72x | 4772.48% |        160.59 |       0.02x |     -97.95% |
| ryml_yaml_ievt_nosty_ostream     |  196.79 |  27.60x | 2660.44% |        283.46 |       0.04x |     -96.38% |
| ryml_yaml_ievt_nosty_ofstream    |  187.55 |  26.31x | 2530.77% |        297.43 |       0.04x |     -96.20% |
| ryml_yaml_ievt_nosty_file        |  207.29 |  29.08x | 2807.75% |        269.10 |       0.03x |     -96.56% |
| ryml_yaml_ievt_nosty_str_file    |  326.35 |  45.78x | 4477.79% |        170.93 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_str_reserve |  571.75 |  80.20x | 7920.16% |         97.56 |       0.01x |     -98.75% |
| ryml_yaml_tree_nosty_str         |  287.82 |  40.37x | 3937.32% |        193.81 |       0.02x |     -97.52% |
| ryml_yaml_tree_nosty_ostream     |  212.88 |  29.86x | 2886.18% |        262.03 |       0.03x |     -96.65% |
| ryml_yaml_tree_nosty_ofstream    |  196.17 |  27.52x | 2651.77% |        284.35 |       0.04x |     -96.37% |
| ryml_yaml_tree_nosty_file        |  237.99 |  33.38x | 3238.40% |        234.38 |       0.03x |     -97.00% |
| ryml_yaml_tree_nosty_str_file    |  273.78 |  38.40x | 3740.38% |        203.75 |       0.03x |     -97.40% |
| fyaml_str_reserve                |   20.88 |   2.93x |  192.89% |       2671.54 |       0.34x |     -65.86% |
| fyaml_str                        |   21.35 |   3.00x |  199.54% |       2612.25 |       0.33x |     -66.62% |
| fyaml_ostream                    |   20.04 |   2.81x |  181.06% |       2784.03 |       0.36x |     -64.42% |
| yamlcpp_                         |    7.13 |   1.00x |    0.00% |       7824.72 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

