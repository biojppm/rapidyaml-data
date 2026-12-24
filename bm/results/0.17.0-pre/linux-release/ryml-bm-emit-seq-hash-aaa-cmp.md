## emit benchmark: seq-hash-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-hash-aaa-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-hash-aaa-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-hash-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-hash-aaa-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-hash-aaa-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash-aaa: MB/s](./ryml-bm-emit-seq-hash-aaa-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-hash-aaa-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash-aaa: CPU time](./ryml-bm-emit-seq-hash-aaa-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-hash-aaa-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                  emit benchmark: seq-hash-aaa                                 |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1159.92 | 141.35x | 14034.83% |          0.95 |       0.01x |     -99.29% |
| ryml.tree         | 1332.74 | 162.41x | 16140.82% |          0.83 |       0.01x |     -99.38% |
| fyaml_str_reserve |   45.39 |   5.53x |   453.07% |         24.24 |       0.18x |     -81.92% |
| fyaml_str         |   45.57 |   5.55x |   455.28% |         24.14 |       0.18x |     -81.99% |
| fyaml_ostream     |   43.72 |   5.33x |   432.83% |         25.16 |       0.19x |     -81.23% |
| yamlcpp_          |    8.21 |   1.00x |     0.00% |        134.05 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

