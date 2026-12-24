## emit benchmark: dq-tsv-sparse

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-tsv-sparse-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-tsv-sparse-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-tsv-sparse

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-tsv-sparse-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-tsv-sparse-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-sparse: MB/s](./ryml-bm-emit-dq-tsv-sparse-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-tsv-sparse-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-sparse: CPU time](./ryml-bm-emit-dq-tsv-sparse-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-tsv-sparse-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                emit benchmark: dq-tsv-sparse                                 |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         | 1079.15 |   9.22x |  822.34% |          2.03 |       0.11x |     -89.16% |
| ryml.tree         | 1333.03 |  11.39x | 1039.33% |          1.65 |       0.09x |     -91.22% |
| fyaml_str_reserve |   44.40 |   0.38x |  -62.05% |         49.43 |       2.64x |     163.51% |
| fyaml_str         |   44.45 |   0.38x |  -62.01% |         49.38 |       2.63x |     163.23% |
| fyaml_ostream     |   43.94 |   0.38x |  -62.44% |         49.95 |       2.66x |     166.26% |
| yamlcpp_          |  117.00 |   1.00x |    0.00% |         18.76 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

