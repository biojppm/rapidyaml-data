## emit benchmark: seq-hash

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-hash-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-hash-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-hash

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-hash-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-hash-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash: MB/s](./ryml-bm-emit-seq-hash-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-hash-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash: CPU time](./ryml-bm-emit-seq-hash-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-hash-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-hash                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1170.37 | 141.20x | 14019.67% |          0.94 |       0.01x |     -99.29% |
| ryml.tree         | 1340.65 | 161.74x | 16073.92% |          0.82 |       0.01x |     -99.38% |
| fyaml_str_reserve |   41.13 |   4.96x |   396.22% |         26.65 |       0.20x |     -79.85% |
| fyaml_str         |   41.08 |   4.96x |   395.62% |         26.68 |       0.20x |     -79.82% |
| fyaml_ostream     |   40.23 |   4.85x |   385.30% |         27.25 |       0.21x |     -79.39% |
| yamlcpp_          |    8.29 |   1.00x |     0.00% |        132.25 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

