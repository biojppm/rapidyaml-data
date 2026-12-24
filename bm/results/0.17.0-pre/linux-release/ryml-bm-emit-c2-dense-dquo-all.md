## emit benchmark: c2-dense-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-c2-dense-dquo-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-c2-dense-dquo-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: c2-dense-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-c2-dense-dquo-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-c2-dense-dquo-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense-dquo: MB/s](./ryml-bm-emit-c2-dense-dquo-all-mega_bytes_per_second.png)](./ryml-bm-emit-c2-dense-dquo-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense-dquo: CPU time](./ryml-bm-emit-c2-dense-dquo-all-cpu_time_ms.png)](./ryml-bm-emit-c2-dense-dquo-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                        emit benchmark: c2-dense-dquo                                         |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  686.97 |  89.46x |  8845.85% |          0.98 |       0.01x |     -98.88% |
| ryml_yaml_ievt_str               |  722.44 |  94.08x |  9307.72% |          0.93 |       0.01x |     -98.94% |
| ryml_yaml_ievt_ostream           |  592.48 |  77.15x |  7615.40% |          1.13 |       0.01x |     -98.70% |
| ryml_yaml_ievt_ofstream          |  706.94 |  92.06x |  9105.85% |          0.95 |       0.01x |     -98.91% |
| ryml_yaml_ievt_file              |  577.58 |  75.21x |  7421.34% |          1.16 |       0.01x |     -98.67% |
| ryml_yaml_ievt_str_file          |  688.89 |  89.71x |  8870.77% |          0.97 |       0.01x |     -98.89% |
| ryml_yaml_tree_str_reserve       | 1023.43 | 133.27x | 13227.24% |          0.66 |       0.01x |     -99.25% |
| ryml_yaml_tree_str               | 1062.23 | 138.32x | 13732.47% |          0.63 |       0.01x |     -99.28% |
| ryml_yaml_tree_ostream           |  592.96 |  77.22x |  7621.58% |          1.13 |       0.01x |     -98.70% |
| ryml_yaml_tree_ofstream          |  561.60 |  73.13x |  7213.23% |          1.19 |       0.01x |     -98.63% |
| ryml_yaml_tree_file              |  601.12 |  78.28x |  7727.90% |          1.12 |       0.01x |     -98.72% |
| ryml_yaml_tree_str_file          |  984.20 | 128.16x | 12716.37% |          0.68 |       0.01x |     -99.22% |
| ryml_yaml_ievt_nosty_str_reserve |  688.21 |  89.62x |  8861.93% |          0.97 |       0.01x |     -98.88% |
| ryml_yaml_ievt_nosty_str         |  783.31 | 102.00x | 10100.38% |          0.86 |       0.01x |     -99.02% |
| ryml_yaml_ievt_nosty_ostream     |  692.41 |  90.17x |  8916.62% |          0.97 |       0.01x |     -98.89% |
| ryml_yaml_ievt_nosty_ofstream    |  654.55 |  85.24x |  8423.60% |          1.02 |       0.01x |     -98.83% |
| ryml_yaml_ievt_nosty_file        |  625.14 |  81.41x |  8040.67% |          1.07 |       0.01x |     -98.77% |
| ryml_yaml_ievt_nosty_str_file    |  750.09 |  97.68x |  9667.82% |          0.89 |       0.01x |     -98.98% |
| ryml_yaml_tree_nosty_str_reserve | 1022.68 | 133.18x | 13217.51% |          0.66 |       0.01x |     -99.25% |
| ryml_yaml_tree_nosty_str         |  879.72 | 114.56x | 11355.76% |          0.76 |       0.01x |     -99.13% |
| ryml_yaml_tree_nosty_ostream     |  722.72 |  94.11x |  9311.36% |          0.93 |       0.01x |     -98.94% |
| ryml_yaml_tree_nosty_ofstream    |  680.98 |  88.68x |  8767.83% |          0.99 |       0.01x |     -98.87% |
| ryml_yaml_tree_nosty_file        |  689.11 |  89.74x |  8873.63% |          0.97 |       0.01x |     -98.89% |
| ryml_yaml_tree_nosty_str_file    |  829.48 | 108.02x | 10701.56% |          0.81 |       0.01x |     -99.07% |
| fyaml_str_reserve                |  222.33 |  28.95x |  2795.17% |          3.02 |       0.03x |     -96.55% |
| fyaml_str                        |  223.34 |  29.08x |  2808.40% |          3.00 |       0.03x |     -96.56% |
| fyaml_ostream                    |  203.50 |  26.50x |  2549.95% |          3.30 |       0.04x |     -96.23% |
| yamlcpp_                         |    7.68 |   1.00x |     0.00% |         87.36 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

