## emit benchmark: seq-c1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-c1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-c1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-c1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-c1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-c1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c1k: MB/s](./ryml-bm-emit-seq-c1k-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-c1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c1k: CPU time](./ryml-bm-emit-seq-c1k-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-c1k-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-c1k                                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1777.71 | 216.52x | 21551.53% |          0.46 |       0.00x |     -99.54% |
| ryml.tree         | 2422.84 | 295.09x | 29408.91% |          0.34 |       0.00x |     -99.66% |
| fyaml_str_reserve |   43.55 |   5.30x |   430.42% |         18.87 |       0.19x |     -81.15% |
| fyaml_str         |   44.66 |   5.44x |   443.92% |         18.40 |       0.18x |     -81.61% |
| fyaml_ostream     |   44.74 |   5.45x |   444.87% |         18.37 |       0.18x |     -81.65% |
| yamlcpp_          |    8.21 |   1.00x |     0.00% |        100.07 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

