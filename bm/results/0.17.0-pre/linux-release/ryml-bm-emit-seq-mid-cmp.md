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
  * [MB/s](./ryml-bm-emit-seq-mid-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-mid-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-mid: MB/s](./ryml-bm-emit-seq-mid-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-mid-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-mid: CPU time](./ryml-bm-emit-seq-mid-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-mid-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-mid                                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1133.36 | 136.78x | 13578.39% |          0.90 |       0.01x |     -99.27% |
| ryml.tree         | 1284.23 | 154.99x | 15399.26% |          0.79 |       0.01x |     -99.35% |
| fyaml_str_reserve |   41.06 |   4.96x |   395.60% |         24.82 |       0.20x |     -79.82% |
| fyaml_str         |   41.00 |   4.95x |   394.79% |         24.86 |       0.20x |     -79.79% |
| fyaml_ostream     |   39.32 |   4.75x |   374.59% |         25.92 |       0.21x |     -78.93% |
| yamlcpp_          |    8.29 |   1.00x |     0.00% |        123.01 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

