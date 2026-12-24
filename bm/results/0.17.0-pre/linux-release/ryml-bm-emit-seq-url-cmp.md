## emit benchmark: seq-url

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-url-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-url-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-url

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-url-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-url-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url: MB/s](./ryml-bm-emit-seq-url-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-url-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url: CPU time](./ryml-bm-emit-seq-url-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-url-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-url                                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1016.13 | 129.41x | 12841.01% |          0.77 |       0.01x |     -99.23% |
| ryml.tree         | 1113.24 | 141.78x | 14077.79% |          0.70 |       0.01x |     -99.29% |
| fyaml_str_reserve |   41.71 |   5.31x |   431.20% |         18.70 |       0.19x |     -81.17% |
| fyaml_str         |   43.36 |   5.52x |   452.16% |         17.99 |       0.18x |     -81.89% |
| fyaml_ostream     |   41.44 |   5.28x |   427.80% |         18.82 |       0.19x |     -81.05% |
| yamlcpp_          |    7.85 |   1.00x |     0.00% |         99.32 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

