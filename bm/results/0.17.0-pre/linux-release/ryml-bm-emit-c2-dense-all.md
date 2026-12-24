## emit benchmark: c2-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-c2-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-c2-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: c2-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-c2-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-c2-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense: MB/s](./ryml-bm-emit-c2-dense-all-mega_bytes_per_second.png)](./ryml-bm-emit-c2-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense: CPU time](./ryml-bm-emit-c2-dense-all-cpu_time_ms.png)](./ryml-bm-emit-c2-dense-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: c2-dense                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1202.24 | 170.71x | 16970.72% |          0.55 |       0.01x |     -99.41% |
| ryml_yaml_ievt_str               | 1281.68 | 181.99x | 18098.69% |          0.51 |       0.01x |     -99.45% |
| ryml_yaml_ievt_ostream           | 1093.33 | 155.24x | 15424.21% |          0.60 |       0.01x |     -99.36% |
| ryml_yaml_ievt_ofstream          |  961.47 | 136.52x | 13551.98% |          0.69 |       0.01x |     -99.27% |
| ryml_yaml_ievt_file              |  934.98 | 132.76x | 13175.77% |          0.70 |       0.01x |     -99.25% |
| ryml_yaml_ievt_str_file          | 1170.05 | 166.14x | 16513.59% |          0.56 |       0.01x |     -99.40% |
| ryml_yaml_tree_str_reserve       | 1521.16 | 215.99x | 21498.97% |          0.43 |       0.00x |     -99.54% |
| ryml_yaml_tree_str               | 1608.58 | 228.40x | 22740.29% |          0.41 |       0.00x |     -99.56% |
| ryml_yaml_tree_ostream           | 1119.16 | 158.91x | 15790.99% |          0.59 |       0.01x |     -99.37% |
| ryml_yaml_tree_ofstream          |  985.64 | 139.95x | 13895.18% |          0.67 |       0.01x |     -99.29% |
| ryml_yaml_tree_file              | 1065.19 | 151.25x | 15024.73% |          0.62 |       0.01x |     -99.34% |
| ryml_yaml_tree_str_file          | 1425.42 | 202.40x | 20139.67% |          0.46 |       0.00x |     -99.51% |
| ryml_yaml_ievt_nosty_str_reserve | 1169.80 | 166.10x | 16510.06% |          0.56 |       0.01x |     -99.40% |
| ryml_yaml_ievt_nosty_str         |  758.02 | 107.63x | 10663.23% |          0.87 |       0.01x |     -99.07% |
| ryml_yaml_ievt_nosty_ostream     |  678.30 |  96.31x |  9531.15% |          0.97 |       0.01x |     -98.96% |
| ryml_yaml_ievt_nosty_ofstream    |  632.02 |  89.74x |  8874.02% |          1.04 |       0.01x |     -98.89% |
| ryml_yaml_ievt_nosty_file        |  607.14 |  86.21x |  8520.74% |          1.09 |       0.01x |     -98.84% |
| ryml_yaml_ievt_nosty_str_file    |  710.87 | 100.94x |  9993.65% |          0.93 |       0.01x |     -99.01% |
| ryml_yaml_tree_nosty_str_reserve | 1461.30 | 207.49x | 20649.02% |          0.45 |       0.00x |     -99.52% |
| ryml_yaml_tree_nosty_str         |  849.22 | 120.58x | 11958.06% |          0.78 |       0.01x |     -99.17% |
| ryml_yaml_tree_nosty_ostream     |  694.47 |  98.61x |  9760.80% |          0.95 |       0.01x |     -98.99% |
| ryml_yaml_tree_nosty_ofstream    |  644.91 |  91.57x |  9057.14% |          1.02 |       0.01x |     -98.91% |
| ryml_yaml_tree_nosty_file        |  655.93 |  93.14x |  9213.54% |          1.00 |       0.01x |     -98.93% |
| ryml_yaml_tree_nosty_str_file    |  804.45 | 114.22x | 11322.36% |          0.82 |       0.01x |     -99.12% |
| fyaml_str_reserve                |   42.71 |   6.06x |   506.49% |         15.43 |       0.16x |     -83.51% |
| fyaml_str                        |   42.85 |   6.08x |   508.46% |         15.38 |       0.16x |     -83.56% |
| fyaml_ostream                    |   42.86 |   6.09x |   508.54% |         15.37 |       0.16x |     -83.57% |
| yamlcpp_                         |    7.04 |   1.00x |     0.00% |         93.56 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

