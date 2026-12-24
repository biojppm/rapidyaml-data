## emit benchmark: seq-c4k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-c4k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-c4k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-c4k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-c4k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-c4k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c4k: MB/s](./ryml-bm-emit-seq-c4k-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-c4k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c4k: CPU time](./ryml-bm-emit-seq-c4k-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-c4k-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-c4k                                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1790.32 | 216.82x | 21581.76% |          0.46 |       0.00x |     -99.54% |
| ryml.tree         | 2438.65 | 295.33x | 29433.38% |          0.34 |       0.00x |     -99.66% |
| fyaml_str_reserve |   45.51 |   5.51x |   451.18% |         18.01 |       0.18x |     -81.86% |
| fyaml_str         |   45.61 |   5.52x |   452.34% |         17.97 |       0.18x |     -81.90% |
| fyaml_ostream     |   45.68 |   5.53x |   453.20% |         17.95 |       0.18x |     -81.92% |
| yamlcpp_          |    8.26 |   1.00x |     0.00% |         99.28 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

