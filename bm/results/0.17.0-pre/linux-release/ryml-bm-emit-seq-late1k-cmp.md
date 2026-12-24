## emit benchmark: seq-late1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-late1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-late1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-late1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-late1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-late1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-late1k: MB/s](./ryml-bm-emit-seq-late1k-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-late1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-late1k: CPU time](./ryml-bm-emit-seq-late1k-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-late1k-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                   emit benchmark: seq-late1k                                  |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1794.06 | 214.95x | 21395.35% |          0.46 |       0.00x |     -99.53% |
| ryml.tree         | 2455.86 | 294.25x | 29324.61% |          0.33 |       0.00x |     -99.66% |
| fyaml_str_reserve |   45.37 |   5.44x |   443.59% |         18.11 |       0.18x |     -81.60% |
| fyaml_str         |   45.32 |   5.43x |   443.00% |         18.13 |       0.18x |     -81.58% |
| fyaml_ostream     |   45.32 |   5.43x |   442.97% |         18.13 |       0.18x |     -81.58% |
| yamlcpp_          |    8.35 |   1.00x |     0.00% |         98.44 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

