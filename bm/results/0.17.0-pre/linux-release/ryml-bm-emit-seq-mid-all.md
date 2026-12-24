## emit benchmark: seq-mid

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-mid-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-mid-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-mid

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-mid-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-mid-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-mid: MB/s](./ryml-bm-emit-seq-mid-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-mid-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-mid: CPU time](./ryml-bm-emit-seq-mid-all-cpu_time_ms.png)](./ryml-bm-emit-seq-mid-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-mid                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1133.36 | 136.78x | 13578.39% |          0.90 |       0.01x |     -99.27% |
| ryml_yaml_ievt_str               | 1230.38 | 148.49x | 14749.32% |          0.83 |       0.01x |     -99.33% |
| ryml_yaml_ievt_ostream           |  952.02 | 114.90x | 11389.81% |          1.07 |       0.01x |     -99.13% |
| ryml_yaml_ievt_ofstream          |  842.16 | 101.64x | 10063.92% |          1.21 |       0.01x |     -99.02% |
| ryml_yaml_ievt_file              |  867.54 | 104.70x | 10370.22% |          1.17 |       0.01x |     -99.04% |
| ryml_yaml_ievt_str_file          | 1126.08 | 135.91x | 13490.54% |          0.91 |       0.01x |     -99.26% |
| ryml_yaml_tree_str_reserve       | 1284.23 | 154.99x | 15399.26% |          0.79 |       0.01x |     -99.35% |
| ryml_yaml_tree_str               | 1344.43 | 162.26x | 16125.85% |          0.76 |       0.01x |     -99.38% |
| ryml_yaml_tree_ostream           |  917.12 | 110.69x | 10968.62% |          1.11 |       0.01x |     -99.10% |
| ryml_yaml_tree_ofstream          |  851.58 | 102.78x | 10177.57% |          1.20 |       0.01x |     -99.03% |
| ryml_yaml_tree_file              |  941.47 | 113.62x | 11262.46% |          1.08 |       0.01x |     -99.12% |
| ryml_yaml_tree_str_file          | 1210.03 | 146.04x | 14503.77% |          0.84 |       0.01x |     -99.32% |
| ryml_yaml_ievt_nosty_str_reserve | 1135.81 | 137.08x | 13607.91% |          0.90 |       0.01x |     -99.27% |
| ryml_yaml_ievt_nosty_str         |  691.90 |  83.51x |  8250.50% |          1.47 |       0.01x |     -98.80% |
| ryml_yaml_ievt_nosty_ostream     |  547.64 |  66.09x |  6509.38% |          1.86 |       0.02x |     -98.49% |
| ryml_yaml_ievt_nosty_ofstream    |  549.01 |  66.26x |  6525.98% |          1.86 |       0.02x |     -98.49% |
| ryml_yaml_ievt_nosty_file        |  542.74 |  65.50x |  6450.30% |          1.88 |       0.02x |     -98.47% |
| ryml_yaml_ievt_nosty_str_file    |  657.08 |  79.30x |  7830.19% |          1.55 |       0.01x |     -98.74% |
| ryml_yaml_tree_nosty_str_reserve | 1284.63 | 155.04x | 15404.11% |          0.79 |       0.01x |     -99.36% |
| ryml_yaml_tree_nosty_str         |  656.17 |  79.19x |  7819.20% |          1.55 |       0.01x |     -98.74% |
| ryml_yaml_tree_nosty_ostream     |  556.11 |  67.12x |  6611.59% |          1.83 |       0.01x |     -98.51% |
| ryml_yaml_tree_nosty_ofstream    |  541.26 |  65.32x |  6432.40% |          1.88 |       0.02x |     -98.47% |
| ryml_yaml_tree_nosty_file        |  549.71 |  66.34x |  6534.35% |          1.85 |       0.02x |     -98.49% |
| ryml_yaml_tree_nosty_str_file    |  620.72 |  74.91x |  7391.46% |          1.64 |       0.01x |     -98.67% |
| fyaml_str_reserve                |   41.06 |   4.96x |   395.60% |         24.82 |       0.20x |     -79.82% |
| fyaml_str                        |   41.00 |   4.95x |   394.79% |         24.86 |       0.20x |     -79.79% |
| fyaml_ostream                    |   39.32 |   4.75x |   374.59% |         25.92 |       0.21x |     -78.93% |
| yamlcpp_                         |    8.29 |   1.00x |     0.00% |        123.01 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

