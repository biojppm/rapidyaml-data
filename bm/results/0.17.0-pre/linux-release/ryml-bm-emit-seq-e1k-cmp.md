## emit benchmark: seq-e1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-e1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-e1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-e1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-e1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-e1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-e1k: MB/s](./ryml-bm-emit-seq-e1k-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-e1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-e1k: CPU time](./ryml-bm-emit-seq-e1k-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-e1k-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-e1k                                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1790.09 | 225.97x | 22496.81% |          0.46 |       0.00x |     -99.56% |
| ryml.tree         | 2364.47 | 298.47x | 29747.48% |          0.35 |       0.00x |     -99.66% |
| fyaml_str_reserve |   45.48 |   5.74x |   474.14% |         18.06 |       0.17x |     -82.58% |
| fyaml_str         |   45.52 |   5.75x |   474.61% |         18.05 |       0.17x |     -82.60% |
| fyaml_ostream     |   45.19 |   5.70x |   470.46% |         18.18 |       0.18x |     -82.47% |
| yamlcpp_          |    7.92 |   1.00x |     0.00% |        103.71 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

